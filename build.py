from pathlib import Path
import json,csv
p=Path(__file__).parent
units=[]; words=[]; seen={}
translations=[
['Hello!','Hello, sir!','How are you?','Fine, thank you. And you?'],
['Hello, my name is Alex.','Nice to meet you! I’m Marie.','Are you American?','Yes, I am American.'],
['How old are you?','I am thirty years old.','Do you have a phone number?','Yes, of course.'],
['What is this?','It is a book.','And this?','It is a key.'],
['Do you have children?','No, but I have two dogs.','And your family?','My family lives in the United States.'],
['Are you working today?','Yes, I’m working this morning.','Do you speak French?','A little. I’m learning French.'],
['Hello, what would you like?','I would like a coffee and a croissant.','Anything else?','No, thanks. The bill, please.'],
['What time do you get up?','At half past six.','Are you working tomorrow?','Yes, at eight.'],
['Excuse me, where is the station?','Go straight ahead, then left.','Is it far?','No, five minutes on foot.'],
['Do you live in a house?','Yes, a small house.','Is there a garden?','Yes, behind the house.'],
['Hello, how much is this shirt?','Thirty francs.','Can I try it on?','Yes, of course.'],
['Do you speak French?','A little, but I don’t understand very well.','Why are you learning French?','Because I live in Switzerland.'],
['Are you okay?','Not very well. I have a headache.','Do you want some water?','Yes, thank you.'],
['Do you want to come tonight?','I can’t, I have to work.','And tomorrow?','Tomorrow I’m going to be free.'],
['What field do you work in?','In construction.','Do you start early?','Yes, at seven.'],
['What do you do at weekends?','I exercise and walk my dogs.','Will the weather be nice tomorrow?','Yes, we’re going to walk.'],
['What did you do yesterday?','I worked, then I exercised.','Did you go to Bern?','Yes, by train.']]
for line in (p/'course.txt').read_text().splitlines():
 if not line.strip():continue
 if line.startswith('# '):
  title,goal,rule,examples,*dialog=line[2:].split('|'); i=len(units); u={'id':f'u{i+1}','title':title,'goal':goal,'rule':rule,'examples':[e.split(' — ',1) for e in examples.split('; ')],'dialogue':list(zip(dialog,translations[i])),'words':[],'quiz':[]};units.append(u)
 elif line.startswith('? '):
  prompt,answer,b,c,why=line[2:].split('|'); assert len({answer,b,c})==3,line;u['quiz'].append({'prompt':prompt,'answer':answer,'options':[answer,b,c],'why':why})
 else:
  fr,en=line.split('|');key=(fr.casefold(),en.casefold());
  if key not in seen:
   w={'id':f'w{len(words)+1}','fr':fr,'en':en,'unit':u['id']};words.append(w);seen[key]=w['id']
  u['words'].append(seen[key])
assert len(units)==len(translations)
assert all(len(u['quiz'])==5 for u in units)
(p/'data.js').write_text('const WORDS = '+json.dumps(words,ensure_ascii=False)+';\nconst UNITS = '+json.dumps(units,ensure_ascii=False)+';\n')
with (p/'vocabulary.csv').open('w') as f:
 wr=csv.writer(f);wr.writerow(['French','English','Unit']);wr.writerows((w['fr'],w['en'],next(u['title'] for u in units if u['id']==w['unit'])) for w in words)
print(len(words),'words',len(units),'units',sum(len(u['quiz']) for u in units),'questions')
