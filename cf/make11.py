# textes CurseForge du 30/12 après-midi : notes de version, descriptions de Golden Touch, Sticky Fingers et Fel Pact
import json,html,re
C='/home/claude/evincia-updates/cf/'
m=json.load(open('/home/claude/evincia-updates/manifest.json'))
last={'EvinciaUI':'0.99.50','DuoQuest':'2.41.1','FarmCoach':'6.4.4','ScenicRoute':'0.20.7','CozyCamp':'0.16.0','CarnetAventure':'12.34.3','TightLines':'0.14.2','StickyFingers':'0.6.5','BeastMode':'0.14.0','ManaBreak':'1.10.6','TankRadar':'1.15.0','BattleScars':'0.5.5','WildHeart':'0.6.0'}
def cap(s): s=re.sub(r'^FR : ','',s).strip(); return s[0].upper()+s[1:]
V={};N={}
def ul(l): return '<ul>'+''.join(f'<li><p>{html.escape(cap(x),quote=False)}</p></li>' for x in l)+'</ul>'
for x in m['addons']:
    k=x['folder']
    if k not in last: continue
    en,fr=[],[]
    for c in x['changes']:
        if c['v']==last[k]: break
        en+=c['en']; fr+=c['fr']
    fin=lambda t:'famille Evincia (/famille)' in t or 'Evincia family shelf' in t
    en.sort(key=fin); fr.sort(key=fin)
    V[k]=x['version']; N[k]=f"<h3>English</h3><p><strong>What's new since {last[k]}</strong></p>{ul(en)}<h3>Français</h3><p><strong>Nouveautés depuis la {last[k]}</strong></p>{ul(fr)}"
f=next(x for x in m['addons'] if x['folder']=='FelPact'); V['FelPact']=f['version']
N['FelPact']='<h3>English</h3><p><strong>First release on CurseForge</strong></p>'+ul(["The living grimoire: nine demons, their bond with you, three pages each, your harvested souls and three pacts a day.","Three keys, no target needed: soulstone on the healer, banish, healthstone. With no stone in your bag, the same key makes one.","A gallery of the demons you subjugate.","English, French, German and Spanish."])+'<h3>Français</h3><p><strong>Première version sur CurseForge</strong></p>'+ul(["Le grimoire vivant : neuf démons, leur lien avec toi, trois pages chacun, les âmes récoltées et trois pactes par jour.","Trois touches, sans cible à prendre : la pierre d'âme sur le soigneur, bannir, la pierre de soins. Sans pierre dans le sac, la même touche en crée une.","La galerie des démons que tu asservis.","Français, anglais, allemand et espagnol."])
json.dump({'v':V,'notes':N},open(C+'notes11.json','w'),ensure_ascii=False)
FAM='''<hr>
<h2>📚 The Evincia family</h2>
<p>This addon is part of a family that works well together, and each one works on its own. In game, type <code>/evfamily</code>: a small shelf shows the ones you have and what the others do.</p>
<p>🇫🇷 Cet addon fait partie d'une famille qui va bien ensemble, et chacun marche seul. En jeu, tape <code>/famille</code>.</p>
<h2>💬 Community · Discord</h2>
<p>Questions, bug reports, ideas and update news: join the Evincia Discord: <a href="https://discord.gg/AZwP95xdkG">https://discord.gg/AZwP95xdkG</a></p>
<p>🇫🇷 Questions, bugs, idées : rejoins le Discord Evincia, il y a un salon en français.</p>'''
def L(*x): return '<ul>'+''.join(f'<li><p>{i}</p></li>' for i in x)+'</ul>'
G=f'''<p>IMG:golden/banner-850.png</p>
<h1>Golden Touch</h1>
<p><strong>Everything you touch turns to gold.</strong> What to gather, what to craft, what to sell and for how much, and the best gear upgrades your purse can afford. One addon, one book, one panel at the auction house.</p>
<p><em>Formerly Farm Coach: same addon, same settings, same history, new name. WoW: Forever and Classic Era · English, French, German and Spanish</em></p>
<hr>
<h2>🏛️ The auction house, without the headache</h2>
<p>Open the auction house: one panel, seven tabs.</p>
<p>IMG:golden/golden-gear.jpg</p>
{L("<strong>Sell</strong>: what is worth more here than at a vendor, with a suggested price and your profit after the auction cut. One click posts the item. Choose a number, everything, or stacks.",
"<strong>Gear up</strong> (new): slot by slot, the pieces that improve you <strong>for your spec</strong> without emptying your purse. Best value, cheapest or strongest, with a budget you choose and the gain in % next to each piece. Playing Shadow but looking for a healing set? Pick the other spec.",
"<strong>Shopping, Your auctions, Deals</strong>: what you still need, what you posted, what is underpriced right now.",
"<strong>Professions</strong>: what each craft costs and earns, with the price of every material.",
"<strong>Ledger</strong>: what you really sold, and what it brought you.")}
<p>IMG:golden/golden-sell.jpg</p>
<p>Prices come from its own scan, or from Auctionator, TSM or Auctioneer if you use one. Nothing is ever bought or sold without your click.</p>
<h2>🎒 At the vendor, nothing gets lost</h2>
<p>IMG:golden/golden-vendor.jpg</p>
{L("What to sell here, what to <strong>keep because it is worth more at the auction house</strong>, and the materials your profession needs. Tick, click, done.","<strong>Bags full?</strong> It lists the cheapest stacks to toss, with what they are worth.","<strong>Quest rewards</strong>: a gold coin marks the one that sells for the most.")}
<h2>🔨 Level a profession for less</h2>
<p>IMG:golden/golden-level.jpg</p>
{L("The cheapest path to your goal, the materials you are missing and where to get them, and a Craft button.","Each character only sees its own professions.")}
<h2>🌿 Gather more, search less</h2>
<p>IMG:golden/golden-radar.jpg</p>
{L("<strong>Farm radar</strong>: the minimap goes large in the middle of your screen, with only the dots that matter. The mouse goes through it.","<strong>Your veins and herbs</strong> are remembered for all your characters, on the map and the minimap.","<strong>Gathering loop</strong>: <code>/fc loop</code> plans a round trip through what your character can gather in the zone.","<strong>Dual tracking</strong>: miner and herbalist? It alternates on its own while you move. Off by default.")}
<h2>📖 One book for everything</h2>
<p>Type <code>/fc</code>: a real open book with six bookmarks.</p>
{L("<strong>What to do now?</strong> Sell, go gathering, level a profession, sorted from most to least urgent.","<strong>Your gold per hour</strong>, counted from login with the value of everything you loot, and your best zones ranked.","<strong>I'm looking for…</strong>: type an item, see who drops it, follow the arrow.","<strong>Herbarium</strong>: 28 herbs and 10 veins to collect, plus 12 ranks and your records.")}
<hr>
<h3>Commands</h3>
{L("<code>/fc</code>: open the book · <code>/fc options</code>: every setting","<code>/fc gear</code>: what to wear next · <code>/fc sell</code>: what to sell","<code>/fc radar</code>: the farm radar · <code>/fc loop</code>: the gathering loop","<code>/fc goal 50 1h30 Mount</code>: a timed goal")}
<h3>Good to know</h3>
{L("Coming from Farm Coach? Just update. The folder and the commands did not change.","Something looks wrong? <code>/fc sante</code> builds a report to send me.")}
<hr>
<h2>🇫🇷 En français</h2>
<p><strong>Tout ce que tu touches devient de l'or.</strong> Golden Touch est le nouveau nom de Farm Coach : même addon, mêmes réglages, même historique.</p>
{L("<strong>À l'hôtel des ventes</strong>, un panneau à sept onglets : quoi vendre et à quel prix, en un clic ; <strong>Équiper</strong> (nouveau), les pièces qui t'améliorent pour ta spé selon ta bourse ; courses, enchères, affaires, métiers et bilan de tes ventes.",
"<strong>Chez le marchand</strong> : quoi vendre sur place, quoi garder pour l'HV, quels matériaux acheter.",
"<strong>Tes métiers</strong> : le chemin le moins cher pour monter, avec la liste de ce qui manque.",
"<strong>La récolte</strong> : radar au milieu de l'écran, tes filons et tes herbes retenus sur la carte, boucle de récolte, double pistage.",
"<strong>Le livre</strong> (<code>/fc</code>) : quoi faire maintenant, ton or par heure, tes meilleures zones, l'herbier et tes records.")}
<p>Rien n'est acheté ni vendu sans ton clic. Réglages : <code>/fc options</code>. Équipement : <code>/fc equiper</code>.</p>
{FAM}'''
open(C+'golden-desc.html','w').write(G)
S=f'''<h1>Sticky Fingers</h1>
<p><strong>Pickpocketing becomes a rogue's trade.</strong> Every pocket you pick counts: contracts from the underworld, a reputation to build, lockboxes to open, and 52 painted curiosities found only in certain pockets. Rogues only.</p>
<p><em>WoW: Forever and Classic Era · English, French, German and Spanish</em></p>
<hr>
<h2>🗡️ One key for each trick</h2>
{L("<strong>Pick the pocket, then strike</strong> (new): one press empties the pocket and opens the fight. You choose the opener, or let it use the best one you know.",
"<strong>Lockboxes</strong> (new): one key picks the boxes in your bags, one press per box. The tracker tells you when some are waiting.",
"<strong>Pick Pocket, Sap and Kick</strong> on the mob under your mouse, without changing target.",
"Set them in <code>/sf options</code>: click, then press the key you want.")}
<h2>🧤 Know whose pockets to pick</h2>
{L("<strong>Marks on mobs</strong>: in stealth, a mark shows above mobs that have pockets. It greys out once the pocket is empty and comes back when it has refilled.",
"<strong>A small tracker</strong> that only shows in stealth: today's pockets, coins, contract and streak. It also reminds you when your blade has no poison.")}
<h2>🕯️ 52 curiosities to find</h2>
<p>IMG:sticky-showcase2.jpg</p>
{L("A red bandana folded into a swan, a compass that points to the tavern, a storm in a bottle, a helm turned flowerpot… Odd, funny or precious, each comes from the right pockets.",
"<strong>Two candle-lit showcases and nine collections</strong>: Defias, kobolds, gnolls, murlocs, highway oddities, and now pirates, ogres, trolls and the Scarlet Crusade.",
"Five rarities, from Common to Legendary. Hover a shadow to learn where to look.")}
<h2>📜 A reason to sneak</h2>
{L("<strong>Three contracts a day</strong>, scaled to your level. They only count out in the world: capital guards aren't worth the risk.",
"<strong>Shadow reputation</strong>, from Cutpurse to Prince of Thieves.",
"<strong>Your ledger</strong> (<code>/sf</code>) is a real open book in black leather: everything you stole, your juiciest targets in each zone, your last seven days, and what an hour of pickpocketing earns you.")}
<hr>
<h3>Commands</h3>
{L("<code>/sf</code>: open the ledger · <code>/sf options</code>: settings and keys","<code>/sf marks</code>: marks in stealth, always, or hidden","<code>/sf tracker</code>: tracker in stealth, always, or hidden")}
<h3>Good to know</h3>
{L('You always press the key yourself: the addon never casts on its own. For "pick, then strike", turn on auto loot in the game options.',"Curiosities are collectibles inside the addon. They are not real items and give no advantage in the game.")}
<hr>
<h2>🇫🇷 En français</h2>
<p><strong>Le vol à la tire devient un métier de voleur.</strong> En camouflage, une marque signale les monstres qui ont des poches. Trois contrats de la pègre par jour, une réputation de Tire-laine à Prince des voleurs, et 52 curiosités peintes à ranger dans deux vitrines éclairées à la bougie.</p>
{L("<strong>Une touche pour chaque tour</strong> : vider la poche puis attaquer, crocheter les coffrets de tes sacs, faire les poches, assommer, couper un sort. Le monstre survolé passe en premier. Tout se règle dans <code>/sf options</code>.",
"<strong>Ton carnet</strong> (<code>/sf</code>) : un vrai livre en cuir noir, avec ton butin, tes meilleures cibles par zone et ce qu'une heure de vol te rapporte.")}
<p>Les curiosités sont des objets de collection propres à l'addon : elles ne donnent aucun avantage en jeu.</p>
{FAM}'''
open(C+'sticky-desc.html','w').write(S)
F=f'''<p>IMG:fel/banner-850.png</p>
<h1>Fel Pact</h1>
<p><strong>The warlock's living grimoire, and the soulstone on your healer in one key.</strong> Your demons have a name, a story and a bond with you. Your stones and your Banish are one press away. Warlocks only.</p>
<p><em>WoW: Forever and Classic Era · English, French, German and Spanish</em></p>
<hr>
<h2>💜 Three keys, no target needed</h2>
{L("<strong>Soulstone on the healer</strong>: the one under your mouse first, then your target, then the group's healer, otherwise you.",
"<strong>Banish</strong> the enemy under your mouse, your focus or your target. The button tells you when it is neither a demon nor an elemental.",
"<strong>Healthstone</strong>: its button lights up when your health is low in combat.",
"<strong>No stone in your bag?</strong> The same key makes one.",
"Set them in <code>/pact options</code>. The buttons only show in a group, or when you want.")}
<h2>😈 Nine demons, nine stories</h2>
<p>IMG:fel/fel-incubus.jpg</p>
{L("Every demon you summon joins the grimoire <strong>under its real name</strong>: imp, voidwalker, succubus, incubus, felhunter, infernal, doomguard, and your two steeds.",
"<strong>A bond that grows</strong> with every minute at your side and every victory, from Stranger to Blood-bound. Each step opens a page of its story.",
"<strong>Captives</strong>: every demon you subjugate leaves its name in a page of its own.")}
<h2>🕯️ Souls and pacts</h2>
<p>IMG:fel/fel-grimoire.jpg</p>
{L("<strong>Every soul you drain is written down.</strong> Elites, rares and bosses become trophies.",
"<strong>Three pacts a day</strong>, sealed in wax, scaled to your level.",
"<strong>Infernal power</strong>, from Apprentice Occultist to Arch-Warlock.",
"<strong>A small tracker</strong> while a demon is out: your bond, today's pact, your shards, and whether you have your healthstone and soulstone. It hides in combat.")}
<hr>
<h3>Commands</h3>
{L("<code>/pact</code>: open the grimoire","<code>/pact options</code>: settings and keys","<code>/pact tracker</code>: tracker with a demon out, always, or hidden")}
<h3>Good to know</h3>
{L("You always press the key yourself: the addon never casts on its own.","In dungeons, WoW: Forever hides mob names from addons. The soul still counts, and bosses keep their name.","Bonds, ranks and pages are for the pleasure of it: they give no advantage in the game.")}
<hr>
<h2>🇫🇷 En français</h2>
<p><strong>Le grimoire vivant du démoniste, et la pierre d'âme sur ton soigneur en une touche.</strong></p>
{L("<strong>Trois touches, sans cible à prendre</strong> : la pierre d'âme sur le soigneur, bannir l'ennemi survolé, et la pierre de soins, dont le bouton s'illumine quand ta vie est basse. Sans pierre dans le sac, la même touche en crée une.",
"<strong>Neuf démons</strong> qui entrent au grimoire sous leur vrai nom. Le lien grandit à chaque minute et à chaque victoire, et dévoile leur histoire. Les démons que tu asservis ont leur page.",
"<strong>Les âmes et les pactes</strong> : chaque âme siphonnée est inscrite, les élites, rares et boss deviennent des trophées, et trois pactes t'attendent chaque jour.")}
<p>Le grimoire s'ouvre avec <code>/pact</code>, les touches se règlent dans <code>/pact options</code>. Réservé aux démonistes.</p>
{FAM}'''
open(C+'fel-desc.html','w').write(F)
print(V); [print(k,len(x)) for k,x in (('G',G),('S',S),('F',F))]
