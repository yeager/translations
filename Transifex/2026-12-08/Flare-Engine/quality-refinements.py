import json,requests
from pathlib import Path
base=Path(__file__).parent
fix={
'Show all loot tooltips, except for those that would be obscured by the player or an enemy. Temporarily show all loot tooltips with \'Alt\'.':'Visa alla verktygstips för byteföremål, utom dem som döljs av spelaren eller en fiende. Håll ”Alt” intryckt för att tillfälligt visa alla verktygstips för byteföremål.',
'Always show loot tooltips. Temporarily hide all loot tooltips with \'Alt\'.':'Visa alltid verktygstips för byteföremål. Håll ”Alt” intryckt för att tillfälligt dölja dem.',
'Always hide loot tooltips, except for when a piece of loot is hovered with the mouse cursor. Temporarily show all loot tooltips with \'Alt\'.':'Dölj alltid verktygstips för byteföremål, utom när muspekaren hålls över ett byteföremål. Håll ”Alt” intryckt för att tillfälligt visa alla verktygstips för byteföremål.',
'Controls the type of warning to be activated when the player is below the low health threshold.':'Anger vilken typ av varning som aktiveras när spelarens hälsa understiger gränsvärdet för låg hälsa.',
'When the player\'s health drops below the given threshold, the low health notifications are triggered if one or more of them is enabled.':'När spelarens hälsa sjunker under det angivna gränsvärdet utlöses aviseringar om låg hälsa om minst en sådan avisering är aktiverad.',
'When \'Move hero using mouse\' is enabled, this setting controls if \'Main1\' or \'Main2\' is used to move the hero. If enabled, \'Main2\' will move the hero instead of \'Main1\'.':'När ”Flytta hjälten med musen” är aktiverat styr den här inställningen om ”Main1” eller ”Main2” flyttar hjälten. Om inställningen är aktiverad flyttar ”Main2” hjälten i stället för ”Main1”.',
'When \'Move hero using mouse\' is enabled, this setting controls if the Power assigned to the movement button can be used by targeting an enemy. If this setting is disabled, it is required to use \'Shift\' to access the Power assigned to the movement button.':'När ”Flytta hjälten med musen” är aktiverat styr den här inställningen om förmågan som tilldelats rörelseknappen kan användas genom att rikta in sig på en fiende. Om inställningen är inaktiverad måste du hålla ”Shift” intryckt för att använda förmågan som tilldelats rörelseknappen.',
'When enabled, a virtual gamepad will be added in-game. Other interactions, such as drag-and-drop behavior, are also altered to better suit touch input.':'När det här är aktiverat visas en virtuell handkontroll i spelet. Även andra funktioner, till exempel dra och släpp, anpassas för pekskärm.',
'This item can not be stored in the stash.':'Det här föremålet kan inte förvaras i förrådet.',
'This item can not be stored in the private stash.':'Det här föremålet kan inte förvaras i det privata förrådet.',
'This item can not be stored in the shared stash.':'Det här föremålet kan inte förvaras i det gemensamma förrådet.',
'Stash is full.':'Förrådet är fullt.',
'Can not store item in stash: %s':'Kan inte förvara föremålet i förrådet: %s',
'Pick up item(s):':'Plocka upp föremål:',
'Use or equip item:':'Använd eller utrusta föremål:',
'Lost %s%% of %s.':'Förlorade %s%% av %s.',
'You are already transformed, untransform first.':'Du är redan förvandlad; återgå först till ursprunglig form.',
'Could not untransform at this position.':'Kan inte återgå till ursprunglig form på den här platsen.',
'Total amount of HP.':'Totalt antal LP.',
'Ticks of HP regen per minute.':'Antal återhämtningssteg för LP per minut.',
'Ticks of MP regen per minute.':'Antal återhämtningssteg för MP per minut.',
'HP Regen':'LP-återhämtning',
'MP Regen':'MP-återhämtning',
'Avoidance rating. This value is subtracted from the enemy\'s Accuracy rating to calculate their likeliness to land a direct hit.':'Undvikandepoäng. Det här värdet dras av från fiendens träffsäkerhetspoäng för att beräkna fiendens sannolikhet att träffa dig direkt.',
'Reduces the amount of damage taken.':'Minskar mängden skada du tar.',
'Reduces your chance of stumbling when hit.':'Minskar risken att du tappar balansen när du träffas.',
'X360: Right X-':'X360: Höger X-',
'X360: Right Y+':'X360: Höger Y+',
'X360: Right Y-':'X360: Höger Y-',
'Resist Damage (%s)':'Motstånd mot skada (%s)',
'Prints a list of powers that match a search term. No search term will list all items':'Skriver ut en lista över förmågor som matchar söktermen. Om ingen sökterm anges visas alla föremål',
'Prints out the active campaign statuses that match a search term. No search term will list all active statuses':'Skriver ut aktiva kampanjstatusar som matchar söktermen. Om ingen sökterm anges visas alla aktiva statusar',
'Prints a list of items that match a search term. No search term will list all items':'Skriver ut en lista över föremål som matchar söktermen. Om ingen sökterm anges visas alla föremål',
'This item can not be stored in the stash.':'Det här föremålet kan inte förvaras i förrådet.',
'This item can not be stored in the private stash.':'Det här föremålet kan inte förvaras i det privata förrådet.',
'This item can not be stored in the shared stash.':'Det här föremålet kan inte förvaras i det gemensamma förrådet.',
}
all_changes={}
for slug in ['data-pot','engine-pot']:
 D=base/slug;p=D/'rows.json';rows=json.loads(p.read_text());changes=[]
 for x in rows:
  if x['source'] in fix and x['target']!=fix[x['source']]:x['target_before']=x['target'];x['target']=fix[x['source']];changes.append(x)
 p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(D/'quality-refinements.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n');all_changes[slug]=changes;print(slug,'refinements',len(changes))
 if changes:
  tok=next(z.split('=',1)[1] for z in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if z.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
  for i in range(0,len(changes),80):
   b=changes[i:i+80];r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in b]},timeout=90);r.raise_for_status();print('PATCH',slug,len(b))
(base/'quality-refinements.json').write_text(json.dumps(all_changes,ensure_ascii=False,indent=2)+'\n')
