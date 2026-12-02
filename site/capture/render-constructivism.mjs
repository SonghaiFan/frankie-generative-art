/** Maintenance export: execute the original audited sketch, record p5 primitives.
 * Requires the repository's existing TypeScript dependency; never run by Pages.
 * CoreGraphics replays the drawing operations at high pixel density.
 */
import fs from 'node:fs';
import vm from 'node:vm';
import path from 'node:path';
import ts from 'typescript';
import crypto from 'node:crypto';
const root=path.resolve(import.meta.dirname,'../..');
const input=path.join(root,'visual_styles/abstract.ts');const source=fs.readFileSync(input,'utf8');
const ast=ts.createSourceFile(input,source,ts.ScriptTarget.Latest,true);let sketch;
function visit(node){
 if(ts.isObjectLiteralExpression(node)){
  const id=node.properties.find(p=>ts.isPropertyAssignment(p)&&p.name.getText(ast)==='id');
  if(id&&id.initializer.text==='constructivism')sketch=node.properties.find(p=>ts.isPropertyAssignment(p)&&p.name.getText(ast)==='sketch')?.initializer;
 }
 ts.forEachChild(node,visit);
}
visit(ast);if(!sketch)throw Error('Original Constructivism sketch missing');
const code=ts.transpileModule('const sketch = '+sketch.getText(ast)+'; sketch;', {compilerOptions:{target:ts.ScriptTarget.ES2022}}).outputText;
const original=vm.runInNewContext(code,{Math},{timeout:1000});
const ops=[];let rectCenter=false;const modes=[];let state=42;
const p={windowWidth:338,windowHeight:338,width:338,height:338,HSB:'hsb',CENTER:'center',PI:Math.PI,frameCount:1,
 random(a=1,b){state=(Math.imul(1664525,state)+1013904223)>>>0;const r=state/4294967296;return b===undefined?r*a:a+r*(b-a);},
 createCanvas(w,h){this.width=w;this.height=h;},colorMode(){},resizeCanvas(){},
 push(){modes.push(rectCenter);ops.push({op:'push',args:[]});},pop(){rectCenter=modes.pop();ops.push({op:'pop',args:[]});},
 rectMode(mode){rectCenter=mode==='center';},
 rect(x,y,w,h){ops.push({op:'rect',args:rectCenter?[x-w/2,y-h/2,w,h]:[x,y,w,h]});},
};
for(const op of ['background','stroke','strokeWeight','line','noStroke','translate','scale','fill','circle','rotate'])p[op]=(...args)=>ops.push({op,args});
original(p,'Constructivism');p.setup();p.draw();
const output=process.argv[2]||'/private/tmp/frankie-art-commands.json';
fs.writeFileSync(output,JSON.stringify({width:338,height:338,density:4,source:'visual_styles/abstract.ts#constructivism',sourceSha256:crypto.createHash('sha256').update(sketch.getText(ast)).digest('hex'),randomSeed:42,frame:1,ops},null,2));
console.log(output);
