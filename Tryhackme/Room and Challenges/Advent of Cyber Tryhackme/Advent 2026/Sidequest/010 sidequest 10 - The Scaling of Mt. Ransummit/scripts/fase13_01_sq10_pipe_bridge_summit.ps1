# Fuente y referencia: RenatoCDM - https://github.com/RenatoCDM/guias-tryhackme-ptbr-publico/blob/d4f59f33b532da70f326b6af90a19226e2f4949d/series/advent-of-cyber/advent-of-cyber-2026-sidequest/side-quest-10-the-scaling-of-mt-ransummit.md?plain=1#L4
param(
    [Parameter(Mandatory = $true)][string]$PipeName,
    [Parameter(Mandatory = $true)][string]$AllowedCidr
)

$ErrorActionPreference = 'Stop'

# Run on the SQ10 SUMMIT-DC. SMB clients open \\SUMMIT-DC\IPC$\PIPE_NAME.
# Each TCP flow uses two pipe instances, one for each direction, paired by UUID.
$source = @'
using System;
using System.Collections.Generic;
using System.IO;
using System.IO.Pipes;
using System.Net;
using System.Net.Sockets;
using System.Text;
using System.Threading;

public static class Sq10SummitPipeBridge
{
    private static string PipeName;
    private static uint AllowedNetwork;
    private static uint AllowedMask;
    private static readonly object PairLock = new object();
    private static readonly Dictionary<string, Pair> Pairs = new Dictionary<string, Pair>();

    private sealed class Pair
    {
        public NamedPipeServerStream Up;
        public NamedPipeServerStream Down;
        public string Host;
        public int Port;
    }

    public static void Run(string pipeName, string allowedCidr)
    {
        if (!System.Text.RegularExpressions.Regex.IsMatch(pipeName, "^[A-Za-z0-9_-]{1,64}$"))
            throw new ArgumentException("invalid pipe name");
        string[] cidr = allowedCidr.Split('/');
        IPAddress address;
        int prefix;
        if (cidr.Length != 2 || !IPAddress.TryParse(cidr[0], out address) ||
            !Int32.TryParse(cidr[1], out prefix) || prefix < 0 || prefix > 32 ||
            address.AddressFamily != AddressFamily.InterNetwork)
            throw new ArgumentException("expected IPv4 CIDR");
        PipeName = pipeName;
        AllowedMask = prefix == 0 ? 0u : (UInt32.MaxValue << (32 - prefix));
        AllowedNetwork = AsUInt32(address) & AllowedMask;
        while (true)
        {
            NamedPipeServerStream pipe = new NamedPipeServerStream(
                PipeName, PipeDirection.InOut, 254, PipeTransmissionMode.Byte,
                PipeOptions.Asynchronous, 16384, 16384);
            try
            {
                pipe.WaitForConnection();
                ThreadPool.QueueUserWorkItem(delegate(object state) {
                    Accept((NamedPipeServerStream)state);
                }, pipe);
            }
            catch
            {
                pipe.Dispose();
                Thread.Sleep(200);
            }
        }
    }

    private static void Accept(NamedPipeServerStream pipe)
    {
        try
        {
            // "SQ10", 16-byte UUID, role (0=up, 1=down), host length, port BE.
            byte[] header = ReadExact(pipe, 24);
            if (header[0] != 83 || header[1] != 81 ||
                header[2] != 49 || header[3] != 48)
                throw new IOException("bad magic");
            int role = header[20];
            int hostLength = header[21];
            int port = (header[22] << 8) | header[23];
            if (role > 1 || hostLength < 1 || port < 1)
                throw new IOException("bad request");
            string host = Encoding.ASCII.GetString(ReadExact(pipe, hostLength));
            string id = Convert.ToBase64String(header, 4, 16);
            Pair ready = null;
            lock (PairLock)
            {
                Pair pair;
                if (!Pairs.TryGetValue(id, out pair))
                {
                    pair = new Pair();
                    pair.Host = host;
                    pair.Port = port;
                    Pairs.Add(id, pair);
                }
                if (!String.Equals(pair.Host, host, StringComparison.OrdinalIgnoreCase) ||
                    pair.Port != port || (role == 0 && pair.Up != null) ||
                    (role == 1 && pair.Down != null))
                    throw new IOException("pair mismatch");
                if (role == 0) pair.Up = pipe;
                else pair.Down = pipe;
                if (pair.Up != null && pair.Down != null)
                {
                    Pairs.Remove(id);
                    ready = pair;
                }
            }
            if (ready != null)
                ThreadPool.QueueUserWorkItem(delegate(object state) {
                    Relay((Pair)state);
                }, ready);
        }
        catch
        {
            try { pipe.Dispose(); } catch { }
        }
    }

    private static byte[] ReadExact(Stream stream, int count)
    {
        byte[] data = new byte[count];
        int done = 0;
        while (done < count)
        {
            int n = stream.Read(data, done, count - done);
            if (n == 0) throw new EndOfStreamException();
            done += n;
        }
        return data;
    }

    private static uint AsUInt32(IPAddress address)
    {
        byte[] b = address.GetAddressBytes();
        if (b.Length != 4) throw new ArgumentException("IPv4 required");
        return ((uint)b[0] << 24) | ((uint)b[1] << 16) |
            ((uint)b[2] << 8) | b[3];
    }

    private static void Relay(Pair pair)
    {
        TcpClient tcp = null;
        try
        {
            IPAddress[] addresses = Dns.GetHostAddresses(pair.Host);
            IPAddress target = null;
            foreach (IPAddress address in addresses)
            {
                if (address.AddressFamily == AddressFamily.InterNetwork &&
                    (AsUInt32(address) & AllowedMask) == AllowedNetwork)
                {
                    target = address;
                    break;
                }
            }
            if (target == null) throw new IOException("target outside allowed CIDR");
            tcp = new TcpClient();
            tcp.Connect(target, pair.Port);
            pair.Down.WriteByte(0); // Connection ready.
            pair.Down.Flush();
            NetworkStream net = tcp.GetStream();
            ThreadPool.QueueUserWorkItem(delegate(object state) {
                try { Copy(pair.Up, net); }
                catch { }
                finally { try { tcp.Close(); } catch { } }
            });
            Copy(net, pair.Down);
        }
        catch
        {
            try { pair.Down.WriteByte(1); pair.Down.Flush(); } catch { }
        }
        finally
        {
            try { if (tcp != null) tcp.Close(); } catch { }
            try { pair.Up.Dispose(); } catch { }
            try { pair.Down.Dispose(); } catch { }
        }
    }

    private static void Copy(Stream source, Stream target)
    {
        byte[] buffer = new byte[8192];
        int count;
        while ((count = source.Read(buffer, 0, buffer.Length)) > 0)
        {
            target.Write(buffer, 0, count);
            target.Flush();
        }
    }
}
'@

Add-Type -TypeDefinition $source -Language CSharp
[Sq10SummitPipeBridge]::Run($PipeName, $AllowedCidr)
