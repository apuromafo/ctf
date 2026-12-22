https://static-labs.tryhackme.cloud/sites/mt-ransummit-unlock/


when end
      <section id="resultPanel">
      <div class="thm-result thm-result-ok">
        <h2>Room unlocked</h2>
        <p class="thm-result-url">https://tryhackme.com/jr/sq10-the-scaling-of-mt-ransummit-3d4r</p>
        <div class="thm-result-actions">
          <a class="thm-btn thm-btn-primary" href="https://tryhackme.com/jr/sq10-the-scaling-of-mt-ransummit-3d4r" target="_blank" rel="noopener noreferrer">Open room</a>
          <button class="thm-btn" id="copyLink">Copy link</button>
        </div>
        <p id="copyMsg" class="thm-dev-msg"></p>
      </div></section>



🏔️The Peak
Nine provisions. Nine hundred metres.

Nobody from Cypher Creek has ever climbed this high, and the town below has stopped believing anyone could.

Sheriff Hashley told you the rest over the diner's last pot of coffee:

“Five years ago a firm called Summit Capital Partners came down the mountain in good suits. Said they could make our money grow ten times over. Smooth fella, name of Andy Tibet. We weren't fools. We gave 'em a little, and we kept the Creek Wallet behind the board. Five trustees, three signatures to move a cent.

“Then the trustees started leaving. Retirement. A job offer. A bad winter. Every empty seat got filled by one of Summit's people. When they had three seats, they voted us out of our own wallet.”

The Creek Wallet is the ledger every coin in Cypher Creek moves through. The inn's till, the co-op's harvest money, every wage in the valley. Without it, nobody in town can buy, sell, save or get paid.

And the Cypher Stream, the only stream in the world that carries data, where wealth once flowed to every door in the valley, now runs one way: uphill. Every night at midnight it syphons what's left of the town up the mountain, where it pools behind Summit's vault door like water behind a dam. Wages bounce. The co-op can't pay its farmers. The inn's lights are going dark.

It took five years, and you, to read Summit's slogan the way it was always meant:

Yield Everything. Trust Implicitly.

The Bandit Yeti never left. He just bought a suit.

And this time, he's learnt. Before anyone could come for the wallet, he broke its key into five pieces and handed one to each member of the Frosty Five, so that nobody could ever put it back together. Taking back the town's own network won't free it. As long as Summit holds the key, Cypher Creek is still owned. And the way into Summit is locked down tight.

Operation Hack Back starts at the bottom of the stream and ends at the vault door. The summit is steep, hostile and unforgiving. Not everyone who starts this climb will finish it.

Reclaim enough of the key. Open the vault. Give Cypher Creek its future back.

🎯Your Objective
□
Open the Creek Wallet's vault door.
□
There are 13 flags on the climb. Each marks ground you've taken back. Submit them in Task 2 as you find them.
📜Rules of Engagement
▸ Scope: the target network reachable over your VPN connection. The VPN gateway itself is out of scope. Do not attack it or pivot through it.
▸ Flag format: THM{...}
▸ Everything you need is in scope. No flag requires guessing, external resources, or brute-forcing the platform. If you find yourself spraying passwords at the internet, you've wandered off the mountain.
▸ This is a network, not a box. Expect to cross several boundaries, and re-orient every time you gain new ground.
Connect to the VPN, start the network, and begin your ascent. Every flag is ground taken back from the Yeti. Submit each one as you reach it.

 
▲
▲
▲
▲
▲
▲
▲
▲
▲
Answer the questions below
The Stream's Public Face (stream-web)

Answer format: ***{***_*******_******_****_********}
answer : THM{th3_str34ns_publ1c_f4c3_7cb4a743}

Check
The Midnight Sweep (stream-broker)

Answer format: ***{********_****_***_******_********}

Check
Where the stream leaves the town (creek-gw)

Answer format: ***{****_***_*****_****_********}

Check
The Town's Records (creek-fs)

Answer format: ***{****_***_*****_**_********}

Check
The Town's Keeper (DC-CREEK)

Answer format: ***{*****_****_****_*****_**_********}

Check
The Town's Crown (DC-CYPHER)

Answer format: ***{*********_*****_******_********}

Check
Andy I. Tibet's Office (SUMMIT-DC)

Answer format: ***{******_*****_**_******_********}

Check
The Vault Door (summit-wallet)

Answer format: ***{***_******_**_*****_********}
