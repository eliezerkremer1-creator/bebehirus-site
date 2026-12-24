const fs=require('fs');const d=require('docx');
const F='David';
const files=['t01','t02','t03','u01','u02','u03','u04','u05','u06','u07','u08','u09','u10','u11','u12'];
const joinPrev=new Set(['t02','u02','u04','u06','u10','u12']); // continue the previous paragraph
let paras=[];
for(const f of files){
  let lines=fs.readFileSync(f+'.txt','utf8').split('\n').filter(l=>l.trim()&&!l.startsWith('## המשך'));
  if(joinPrev.has(f)&&lines.length){paras[paras.length-1]+=' '+lines.shift();}
  paras.push(...lines);
}
function runs(s){const out=[];const re=/\{\{(.*?)\}\}/g;let i=0,m;
 while((m=re.exec(s))){ if(m.index>i)out.push(new d.TextRun({text:s.slice(i,m.index),font:F,size:24,rightToLeft:true}));
  out.push(new d.TextRun({text:m[1],font:F,size:24,rightToLeft:true,highlight:'yellow'})); i=re.lastIndex;}
 if(i<s.length)out.push(new d.TextRun({text:s.slice(i),font:F,size:24,rightToLeft:true}));return out;}
const kids=[];
kids.push(new d.Paragraph({bidirectional:true,spacing:{after:240},children:[new d.TextRun({text:'הקלדה מכתב היד (ענפים ב\'–ז\' מהסריקה החדשה). מילים המסומנות בצהוב הושלמו לפי ההקשר, כי לא היה אפשר לקרוא אותן בוודאות. כדאי לבדוק אותן מול המקור.',font:F,size:20,italics:true,rightToLeft:true})]}));
for(const line of paras){
 if(line.startsWith('## ')){kids.push(new d.Paragraph({bidirectional:true,alignment:d.AlignmentType.CENTER,spacing:{before:300,after:160},keepNext:true,children:[new d.TextRun({text:line.slice(3),font:F,size:30,bold:true,rightToLeft:true})]}));continue;}
 kids.push(new d.Paragraph({bidirectional:true,alignment:d.AlignmentType.BOTH,spacing:{after:160,line:330},children:runs(line)}));}
const doc=new d.Document({sections:[{properties:{page:{margin:{top:1134,bottom:1134,left:1134,right:1134}}},children:kids}]});
d.Packer.toBuffer(doc).then(b=>fs.writeFileSync('ענפים א-ז - מוקלד - מתוקן.docx',b));
