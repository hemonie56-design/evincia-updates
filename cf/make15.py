# notes CurseForge du 01/01/2027, tirées des journaux, depuis la version publiée sur CurseForge
import json,re,sys
exec(open('/home/claude/evincia-updates/cf/make12.py',encoding='utf8').read().split("E=N(")[0])
CF=json.loads(sys.argv[1]) if len(sys.argv)>1 else {'DuoQuest':'2.44.0','EvinciaUI':'0.99.64','CarnetAventure':'12.34.4','TightLines':'0.14.3','CozyCamp':'0.16.1','ScenicRoute':'0.20.8','TankRadar':'1.15.2','ManaBreak':'1.10.8','BeastMode':'0.14.2','StickyFingers':'1.0.1','BattleScars':'0.5.6','FelPact':'1.0.1','FarmCoach':'6.8.0'}
V={a['folder']:a['version'] for a in m['addons']}; v=lambda s:tuple(int(x) for x in s.split('.'))
GR={'EvinciaUI':[('Styles and languages','Styles et langues',['0.99.68']),('Mob bars and combat','Barres de monstres et combat',['0.99.70','0.99.69','0.99.67','0.99.66','0.99.65']),('Party, bags and calm','Groupe, sacs et calme',['0.99.71','0.99.72','0.99.74','0.99.73'])],
    'DuoQuest':[('Your quests','Tes quêtes',['2.47.0','2.46.0','2.45.0','2.44.1','2.44.3']),('Map','Carte',['2.44.2'])]}
def log(a,last):
    o={}
    for p in re.split(r'(?m)^(?=## )',open(f'/home/claude/src/{a}/CHANGELOG.md',encoding='utf8').read()):
        k=re.match(r'## (\d[\d.]*\d)',p)
        if not k or v(k.group(1))<=v(last): continue
        C=lambda s:(s[0].upper()+s[1:]).replace('**','').replace('`','')
        f=[C(x.strip()) for x in re.findall(r'(?m)^- FR ?: ?(.*)$',p)]; e=[C(x.strip()) for x in re.findall(r'(?m)^- EN ?: ?(.*)$',p)]
        assert len(f)==len(e),(a,k.group(1)); o[k.group(1)]=(e,f)
    return o
out={}
for a,last in CF.items():
    L=log(a,last); assert L,a
    G=GR.get(a) or [(None,None,list(L))]
    assert sorted(x for g in G for x in g[2])==sorted(L),(a,list(L))
    flat=lambda g,i:[t for k in g[2] for t in L[k][i]]
    def R(i,j): return ''.join((f'<p><strong>{g[i]}</strong></p>' if g[i] else '')+ul(flat(g,j)) for g in G)
    out[a]=f"<h3>English</h3><p>What's new since {last}. After updating, quit the game completely and start it again.</p>{R(0,0)}<h3>Français</h3><p>Nouveautés depuis la {last}. Après la mise à jour, quitte complètement le jeu puis relance-le.</p>{R(1,1)}"
    assert 'Dead Ends' not in out[a]; print(a,last,'->',V[a],len(out[a]))
json.dump({'v':{a:V[a] for a in out},'notes':out},open('/home/claude/evincia-updates/cf/notes15.json','w'),ensure_ascii=False)
