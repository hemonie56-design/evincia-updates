import json,html
exec(open('/home/claude/evincia-updates/cf/make12.py',encoding='utf8').read().split("json.dump(")[0].replace("What's new since {last}","What's new since {last}"))
V={'DuoQuest':'2.44.0'}
t=lambda l:ul(l)
en=['Map and minimap: real painted signs. Swords, pouch, gauntlet, gear and banner on a metal ring in the quest\'s color. "!", "?", portals, skulls, chests, books, boats and zeppelins are repainted too. Prefer the former dots? Tick "Simple flat icons" in the map settings.','Buff bar: the key and the time left no longer overlap, and a gamepad button no longer shows when you play with the keyboard.','A gamepad that is plugged in but not used no longer changes what the L key does.']
fr=["Carte et minimap : de vrais signes peints. Épées, bourse, gantelet, engrenage et étendard sur un anneau de métal à la couleur de la quête. « ! », « ? », portails, crânes, coffres, livres, bateaux et zeppelins sont repeints aussi. Tu préfères les pastilles d'avant ? Coche « Pastilles simples » dans les réglages de la carte.","Barre de buffs : la touche et le temps restant ne se chevauchent plus, et un bouton de manette ne s'affiche plus quand tu joues au clavier.","Une manette branchée mais inutilisée ne change plus le rôle de la touche L."]
D=D.replace("<p><strong>Gamepad</strong></p>","<p><strong>New signs (2.44.0)</strong></p>"+t(en)+"<p><strong>Gamepad</strong></p>").replace("<p><strong>Manette</strong></p>","<p><strong>Nouveaux signes (2.44.0)</strong></p>"+t(fr)+"<p><strong>Manette</strong></p>")
assert D.count('2.44.0')==2
json.dump({'v':V,'notes':{'DuoQuest':D}},open('/home/claude/evincia-updates/cf/notes13.json','w'),ensure_ascii=False); print(len(D))
