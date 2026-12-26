"""Small independently authored C2 models. No game or SDK files needed to run the tests."""
from __future__ import annotations
import json, zipfile
from pathlib import Path
from PIL import Image,ImageDraw


def project(name,first,plugins,objects,layouts,sheets):
    return {'project':[None,first,plugins,objects,[],layouts,sheets,[],'media/',False,480,270,
                       4,True,False,True,'1.0.0',True,False,2,0,30,False,True,1,False,name,False,[]]}


def save(path,model,refs,*,external=False,wrapped=False):
    path.mkdir(exist_ok=True,parents=True)
    raw=json.dumps(model,ensure_ascii=False,separators=(',',':'))
    if wrapped:raw='var projectData = '+raw+';'
    (path/'data.js').write_text(raw,encoding='utf-8-sig')
    (path/('objrefs.js' if external else 'c2runtime.js')).write_text(
        'cr.getObjectRefTable = function () { return [\n  '+',\n  '.join(refs)+'\n];};',encoding='utf-8')
    return path


def pack(src,archive):
    with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED) as z:
        for f in src.rglob('*'):
            if f.is_file():z.write(f,'Demo/www/'+f.relative_to(src).as_posix())
    return archive


def obj(name,ref,sid,variables=None,texture=None,animations=None,behaviors=None,global_props=None):
    row=[name,ref,False,variables or [],len(behaviors or []),0,texture,animations,behaviors or [],False,False,sid,[],None]
    if global_props is not None:row.append(global_props)
    return row


def layer(name,idx,sid,instances):
    return [name,idx,sid,True,[29,40,67],idx!=0,1,1,1,False,False,1,0,0,instances,[]]


def world(x,y,w,h):
    return [x,y,0,w,h,0,0,1,0.5,0.5,0,0,[]]


def cnd(i,fn,sid,params=None,behavior=None):
    return [i,fn,behavior,0,False,False,False,sid,False]+([params] if params else [])


def act(i,fn,sid,params=None,behavior=None):
    return [i,fn,behavior,sid,False]+([params] if params else [])


def block(sid,conditions,actions,kids=None,group=None):
    return [0,group,False,None,sid,conditions,actions]+([kids] if kids else [])


def banner(path,wrapped=False):
    refs=['cr.plugins_["Text"]','cr.system_object.prototype.cnds.OnLayoutStart',
          'cr.plugins_.Text.prototype.acts.SetText','cr.system_object.prototype.exps.uppercase']
    types=[obj('Banner',0,101)]
    instances=[[world(240,130,420,56),0,14,[],[],['Ready',0,'Arial,-20',0xD79F34,1,1,4,0,0]]]
    layout=['Intro',480,270,False,'Welcome',120,[layer('Front',0,121,instances)],[],[]]
    s=['Welcome',[[1,'caption',1,'Say "Hello"',False,True,205,False],
        block(201,[cnd(-1,1,202)],[act(0,2,203,[[7,[19,3,[[23,'caption']]]]])])]]
    p=project('青空 Demo','Intro',[[0,False,True,True,True,True,True,True,True,False]],types,[layout],[s])
    return save(path,p,refs,external=True,wrapped=wrapped)


def orbital(path):
    refs=['cr.plugins_.Keyboard','cr.plugins_.Sprite','cr.plugins_.Function','cr.behaviors.EightDir',
          'cr.plugins_.Keyboard.prototype.cnds.OnKey','cr.behaviors.EightDir.prototype.acts.SetSpeed',
          'cr.plugins_.Sprite.prototype.acts.SetBoolInstanceVar','cr.plugins_.Function.prototype.acts.CallFunction',
          'cr.plugins_.Function.prototype.cnds.OnFunction','cr.plugins_.Function.prototype.exps.Param',
          'cr.plugins_.Sprite.prototype.acts.SetX','cr.system_object.prototype.cnds.IsGroupActive',
          'cr.plugins_.Sprite.prototype.acts.SetInstanceVar','cr.system_object.prototype.cnds.OnLayoutStart',
          'cr.system_object.prototype.acts.GoToLayout','cr.plugins_.Sprite.prototype.exps.X',
          'cr.behaviors.EightDir.prototype.exps.Speed','cr.plugins_.TiledBg','cr.plugins_.Sprite.prototype.cnds.IsOverlapping']
    folder=path/'images';folder.mkdir(parents=True,exist_ok=True)
    image=Image.new('RGBA',(34,16),(0,0,0,0));d=ImageDraw.Draw(image)
    d.ellipse([1,1,14,14],fill='#f98950');d.rectangle([19,1,32,14],fill='#5ae4c2')
    image.save(folder/'orb-sheet0.png')
    Image.new('RGB',(7,5),'#5765e3').save(folder/'gate.jpg',quality=95)
    Image.new('RGBA',(8,8),'#243552').save(folder/'sky.png')
    (path/'files').mkdir();(path/'files'/'levels.csv').write_text('label,value\na,42\n',encoding='utf-8')
    def frame(name,x,width,height):
        return ['images/'+name,0,x,0,width,height,1,0.5,0.5,[['tip',0.75,0.5]],[-0.5,-0.5,0.5,-0.5,0.5,0.5],0]
    def anim(sid,frames):return [['Default',4,True,1,0,False,sid,frames]]
    objects=[obj('t0',1,400,[880,881,882],animations=anim(500,[frame('orb-sheet0.png',0,16,16),frame('orb-sheet0.png',18,16,16)]),behaviors=[['EightWay',3,401]]),
        obj('t1',1,402,[880],animations=anim(501,[frame('gate.jpg',0,0,0)])),
        obj('t2',0,403,global_props=[]),obj('t3',2,404,global_props=[]),
        obj('t4',17,405,texture=['images/sky.png',0,0]),obj('Movers',1,406,[880])]
    objects[-1][2]=True
    objects[0][12]=[['tint','Tint']];objects[0][5]=1
    play=world(70,92,16,16);play[12]=[[1,0.7,0.5]]
    a=[play,0,5,[[11,'Score'],[1,'Enabled'],['north','Label']],[[120,400,500,3,3,1,1]],[0,'Default',0,1]]
    b=[world(235,120,7,5),1,6,[[4,'Score']],[],[0,'Default',0,1]]
    sky=[world(240,135,480,270),4,7,[],[],[0,4]]
    layouts=[['Room A',480,270,False,'Main',720,[layer('Background',0,721,[sky]),layer('Actors',1,722,[a,b])],[],[]],
             ['Room B',480,270,False,'Rules',723,[layer('Empty',0,724,[])],[],[]]]
    move=block(901,[cnd(2,4,902,[[9,32]])],[act(0,5,903,[[0,[0,160]]],'EightWay'),act(0,6,904,[[10,1],[3,1]]),
                act(3,7,905,[[1,[2,'Glide']],[13]]),act(3,7,906,[[1,[2,'Glide']],[13,[0,[0,10]]]])])
    group=block(907,[cnd(-1,11,907,[[1,[2,'Input']]])],[],[move],[True,'Input'])
    call=block(908,[cnd(3,8,909,[[1,[2,'Glide']]])],[act(0,10,910,[[0,[4,[20,0,15,False,None],[20,3,9,False,None,[[0,0]]]]]]),
                  act(0,12,911,[[10,2],[1,[2,'Hi "there"\nNext']]])])
    level=block(912,[cnd(0,18,913,[[4,1]])],[act(-1,14,914,[[6,'Room B']])])
    sheets=[['Main',[[2,'Rules',False],group,level]],['Rules',[[1,'Bonus',0,7,False,False,915,False],call]]]
    plugins=[[0,True,False,False,False,False,False,False,False,False],[1,False,True,True,True,True,True,True,True,False],
             [2,True,False,False,False,False,False,False,False,False],[17,False,True,True,True,True,True,True,True,True]]
    p=project('Orbit Demo','Room A',plugins,objects,layouts,sheets);p['project'][4]=[[5,0,1]]
    return save(path,p,refs)


def tile_demo(path):
    refs=['cr.plugins_.Tilemap','cr.system_object.prototype.cnds.EveryTick','cr.plugins_.Tilemap.prototype.acts.SetTile']
    path.mkdir(parents=True,exist_ok=True)
    Image.new('RGB',(32,16),'#8ecdfa').save(path/'tiles.png')
    types=[obj('Ground',0,150,texture=['tiles.png',0,0])]
    w=world(0,0,48,32);w.extend([[3,2,'2x0,1,2x-1,1h']]);w[8:10]=[0,0]
    inst=[w,0,2,[],[],[0,16,16,0,0,0,0,0]]
    l=['Map',480,270,False,'MapLogic',151,[layer('Land',0,152,[inst])],[],[]]
    p=project('Tile Test','Map',[[0,False,True,True,True,False,True,True,True,False]],types,[l],[['MapLogic',[]]])
    return save(path,p,refs)


def addon_demo(path):
    """Small authored plugin + effect fixture. It contains no third-party implementation."""
    refs=['cr.plugins_.UT_MoblieKeyboard','cr.system_object.prototype.cnds.OnLayoutStart',
          'cr.plugins_.UT_MoblieKeyboard.prototype.acts.SetLayout']
    sheet=['Start',[block(300,[cnd(-1,1,301)],[act(0,2,302,[[3,2]])])]]
    layout=['Lobby',480,270,False,'Start',150,[layer('Base',0,151,[])],[],[['demo_shader','TintDemo',[0.4]]]]
    objtypes=[obj('Pad',0,102,global_props=[])]
    data=project('Addon Demo','Lobby',[[0,True]+[False]*8],objtypes,[layout],[sheet])
    save(path,data,refs,external=True)
    (path/'controls.js').write_text('window.MCK={attach:function(){},onReady:function(){}};',encoding='utf-8')
    (path/'c2runtime.js').write_text(r'''throw Error("never execute this input");
cr.plugins_.UT_MoblieKeyboard = function(runtime){this.runtime=runtime;};
(function () {
 var demo=cr.plugins_.UT_MoblieKeyboard.prototype;
 demo.Type=function(){};
 demo.Instance=function(){};
 function Acts(){}
 Acts.prototype.SetLayout=function(index){this.index=index;};
 demo.acts=new Acts();
}());
cr.shaders["demo_shader"] = {src: ["uniform mediump float mixLevel;","void main(void){gl_FragColor=vec4(mixLevel);}"] .join("\n"),
 extendBoxHorizontal: 3, crossSampling: false, animated: true, parameters: [["mixLevel",null,1]] };
''',encoding='utf-8')
    return path


if __name__=='__main__':
    import sys
    root=Path(sys.argv[1])
    banner(root/'Banner')
    orbital(root/'Orbital'/'www')
    tile_demo(root/'TileDemo')
    pack(root/'Orbital'/'www',root/'Orbital.zip')
