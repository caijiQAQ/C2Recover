// Development-only catalog compiler for a trusted locally installed C2 SDK.
// Do not pass a game directory or a downloaded addon here. No Node runtime is shipped.
const fs = require('fs'), vm = require('vm'), path = require('path');
const base = path.resolve(process.argv[2]);
const read = f => fs.readFileSync(f, 'utf8').replace(/^\uFEFF/, '');
const prelude = read(path.join(base, 'edittime_prelude.js'));
const output = {plugins:{},behaviors:{}};
for (const type of Object.keys(output)) {
  for (const folder of fs.readdirSync(path.join(base, type))) {
    const fn = path.join(base, type, folder, 'edittime.js');
    if (!fs.existsSync(fn)) continue;
    const code = read(fn);
    const spec = {cnds:{},acts:{},exps:[]};
    let params = [];
    const box = {
      lang:()=>'', cr:{quad:function(){},rect:function(){},vector2:function(){},RGB:()=>0},
      assert2:()=>{},ACESDone:()=>{}, AddComboParamOption:()=>{}
    };
    for(const name of code.match(/Add\w+Params?\b/g)||[]) {
      box[name] = function(label,desc,init,id){
        params.push([typeof id === 'number' ? id : params.length, String(label)]);
      };
    }
    for(const [fn,k] of [['AddAction','acts'],['AddCondition','cnds'],['AddExpression','exps']]) {
      box[fn]=(id,flags,name,cat,exp,help,sc)=>{
        if(k==='exps') spec.exps.push(exp);
        else spec[k][sc||help] = [id, name, params];
        params=[];
      };
    }
    try {
      const getter = type==='plugins'?'Plugin':'Behavior';
      const s=vm.runInNewContext(prelude+'\n'+code+'\n;Get'+getter+'Settings()',box,{timeout:2500});
      spec.name = s.name; spec.author = s.author; spec.version = s.version;
      spec.flags=s.flags; spec.type=s.type;
      spec.props=(box.property_list||[]).filter(p=>p.type!==6).map(p=>p.type===5?[p.type,p.name,p.param.split('|')]:[p.type,p.name]);
      if (output[type][s.id]) throw Error('Duplicate id '+s.id);
      output[type][s.id] = spec;
    } catch (e) {console.error(fn,e.message); process.exitCode=1;}
  }
  console.log(type,Object.keys(output[type]).length);
}
fs.writeFileSync(path.join(__dirname,'../src/catalog.json'),JSON.stringify(output));
