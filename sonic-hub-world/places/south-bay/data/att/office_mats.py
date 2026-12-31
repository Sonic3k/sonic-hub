"""What the office wears. Plain things share a handful of materials and bring their colour on their corners (`one`), so that the floor is drawn in few calls"""
P = lambda c='#ffffff', r=.6, **k: dict(color=c, rough=r, **k)
T = lambda m, c, t, r=.8, **k: dict(map=m, color=c, tile=list(t) if isinstance(t, (list, tuple)) else [t, t], rough=r, **k)
M = dict(
 polished=T('polished', '#b8ada0', 3.2, .08, shine=5.), slab=T('slab', '#eef0f4', 3.0, .92, nmap='slab_n', nk=.5), ribbed=T('ribbed', '#ffffff', .62, .96), streaks=T('streaks', '#ffffff', 1.9, .96), greycar=T('greycar', '#ffffff', .5, .96), rug=T('rug', '#ffffff', 1.5, .95),
 white=P('#dcdad4', .8, even=True), lam=P('#e3e2de', .30, even=True), panel=T('panel', '#ffffff', .30, .95), shade=T('shade', '#ffffff', .8, .9, thin=.42), darkwood=T('darkwood', '#ffffff', (1.2, .8), .42), brownwood=T('brownwood', '#ffffff', (.6, .6), .38, two=True, twin=True),
 glass=dict(color='#9fb4b8', rough=.03, opacity=.10, two=True, shine=1.), gloss=P(r=.10, shine=1.), foil=dict(color='#b9bcbe', rough=.22, metal=.7, nmap='foil_n', nk=1.1, tile=[.8, .8]),
 matte=P(r=.86), satin=P(r=.5), bent=P(r=.45, two=True, twin=True), metal=P(r=.30, metal=.72), duct=dict(color='#c6cacd', rough=.27, metal=.74, nmap='seams_n', nk=.55, tile=[.42, .42]), net=dict(color='#34363b', rough=.8, opacity=.70, two=True), cloth=P(r=.9, two=True, twin=True, thin=.35),
 stripl=dict(color='#ffffff', rough=.5, emi=(1., .90, .72), lamp='strip'), downl=dict(color='#ffffff', rough=.5, emi=(1., .92, .78), lamp='down'), moon=dict(color='#ffffff', rough=.4, emi=(1., .93, .80), lamp='moon'), violet=dict(color='#ffffff', rough=.5, emi=(.42, .20, 1.), lamp='violet'), exitl=dict(color='#ffffff', rough=.5, emi=(.04, .85, .30), lamp='exit'),
)
one = {n: k + c for k, q in dict(
 matte=dict(orange='#d9661c', yellowcl='#d3a43a', steelgr='#77797a', seam='#3c3d3e', kick='#4a4a4a', blueseat='#1a6f97', darkseat='#262a33', cushion='#23263a', blueso='#1d5f8f', tealp='#1c7f9e', greych='#6f747c', paper='#dcdad2', note='', kraft='#a5805a', bagb='#1c3fae', bagd='#43474d', belt='#1c1c1d', tilec='#d5d5d1', whitev='#d9d6da', navyb='#14405f', boardc='#d9d2bc', sofab='#393c43', stripea='#b8ab9d', stripeb='#5d5049', easelb='#1b1b1c', stripel='#7d6f4c'),
 satin=dict(cap='#d6d6d3', greyboard='#a5a095', yellow='#dbb14a', blueb='#1f6ea6', creamb='#d9cfb4', whitep='#dedcd5', bluegr='#5f7788', bronze='#2b2724', shadebar='#b9b2a4', brownw='#6d4a30', greytop='#7d8187', band='#4d5154', plastic='#17181a', pc='#111214', frame='#a5a7a6', greyp='#a4a5a4', grille='#5a5d5f', bluew='#23407f', palew='#c9bd98', sky='#2e9ac4', red='#b8322c', purple='#3f2f86', binderb='#23456f', redbox='#a8322b', greenbx='#5d8f35', mugw='#d9d8d2', mugr='#a02823', joint='#30383a', iron='#2b2624', shaft='#8d8a9c', endc='#5b564d', cupg='#9db83c', signgr='#1d4a35'),
 gloss=dict(orangegl='#ee4f1e', darktop='#23262a', screen='#0a0c0f', blackgl='#0b0c0e', boardw='#e2e4e3', bulbg='#c9c3ae', moonoff='#dcdad2'),
 bent=dict(whitesh='#d8d8d4', tansh='#b89a72', binm='#8f8f8c'),
 metal=dict(chrome='#cdd1d4', alu='#b4b7ba', alul='#a3a6a8', steel='#a9acad', steelfr='#8f9293', silverp='#aeb1b3', zinc='#a7abad', zincd='#83878a'),
 cloth=dict(mesh='#4a4c52', curtain='#8f9292', sheetp='#d9d8d3'), glass=dict(pane='', panebox='')).items() for n, c in q.items()}
