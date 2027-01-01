const fs=require('fs'),assert=require('assert');
let html=fs.readFileSync('viewer.html','utf8').replace('MODELS_DATA',fs.readFileSync('models.json','utf8')).replace('INK_DATA',fs.readFileSync('ink.json','utf8'));
fs.writeFileSync('work/ModelTeX-3ddice.html',html);
const elements={};const document={querySelectorAll:()=>[],getElementById:id=>elements[id]??={value:id==='opacity'?15:'#112233',checked:id==='shade'}};
eval(html.split('<script>')[1].split('</script>')[0]+`
for(let i=0;i<data.length;i++){
choose(i);reset();for(const key of Object.keys(m.views)){preset(key);assert.deepStrictEqual(axes.map(a=>+$(a).value),m.views[key]);assert($('code').textContent.includes('view='+key));assert(!/NaN|undefined/.test($('stage').innerHTML))}reset();assert.deepStrictEqual(axes.map(a=>+$(a).value),data[i].pose);for(let j=0;j<8;j++){
$('lines').checked=j&1;$('faces').checked=j&2;$('blank').checked=j&4;
$('x').value=17*j;draw();let svg=$('stage').innerHTML;
assert(svg.includes('data-id'));assert(!/NaN|undefined|Infinity/.test(svg));
assert.equal(svg.includes('stroke-dasharray'),!!(j&1));if(j&4)assert(!svg.includes('fill-rule'));
}}
console.log('480 views OK')`);