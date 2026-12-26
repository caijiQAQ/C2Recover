"""Stable editor declarations for C2 compatibility addons. No exported JavaScript.

ACE IDs for SysExt, lg_Shake and ValerypopoffJS follow their C2 declarations.
The other IDs are paired with the generated edittime.js. Preserve existing IDs
when expanding an interface. Never apply these IDs to external addons.
"""
from __future__ import annotations
import json


def curves(kinds):
    return ['ease'+mode+kind for kind in kinds.split() for mode in ('In','Out','InOut')]


BASE = curves('Quad Cubic Quart Quint Sine Expo Circ')
EASE = ['Linear'] + BASE + ['Custom JS','Custom Construct','Lerp'] + curves('Back Elastic Bounce Smoothstep')
TWEEN = BASE + curves('Elastic Back Bounce') + ['Linear']
FONT_EASE = ['linear'] + BASE + ['easeOutBounce'] + curves('Back') + [
    'elastic','swingFromTo','swingFrom','swingTo','bounce','bouncePast','easeFromTo','easeFrom','easeTo']
LITE = ['Linear'] + curves('Quad Cubic Quart Quint Circle Back Elastic Bounce Smoothstep')
PROPS = 'Position|Size|Width|Height|Angle|Opacity|Value|Horizontal|Vertical|Scale'
HOTSPOTS = 'Top-left|Top|Top-right|Left|Center|Right|Bottom-left|Bottom|Bottom-right'
ORIGINS = 'Top-left|Top|Top-right|Left|Right|Bottom-left|Bottom|Bottom-right|Center'
BLENDS = ('Normal|Additive|XOR|Copy|Destination over|Source in|Destination in|Source out|'
          'Destination out|Source atop|Destination atop')
LAYOUTS = 'Layout 1|Layout 2|Layout 3|Layout 4'
BUTTONS = 'Restart|Heal|Extra 1|Extra 2|Extra 3|Extra 4'
TOGGLE = 'Enabled|Disabled'
ABS = 'Absolute|Relative'
ENFORCE = 'Compromise|Enforce'
NO_YES = 'No|Yes'


def combo(label, choices):
    return ('ComboParam',label,choices.split('|') if isinstance(choices,str) else choices)


def num(label): return ('NumberParam',label)
def string(label): return ('StringParam',label)
def anytype(label): return ('AnyTypeParam',label)


OBJ = ('ObjectParam','Object')
CMP = ('CmpParam','Comparison')
REST = ('VariadicParams','Parameter {n}')
TAG = string('Tag')
SETTER = string('Function')
VALUE = num('Value')
DURATION = num('Duration')
START_END = [num('Start'),num('End')]
ALIAS = string('Alias expression')
CODE = string('JS code')
CALL = string('JS function name')
RANGE = combo('Selection','Current selection|All instances')
TWEEN_END = [DURATION,combo('Mode','Once|Ping-pong once|Ping-pong repeat'),combo('Start now',NO_YES)]
PICK = [OBJ,num('UID'),RANGE]
DIMENSIONS = [num('Width'),num('Height')]
ON_OFF = [combo('State','Disabled|Enabled')]

# (editor ID, script name, parameters, optional flags or expression return type).
# An asterisk on an expression denotes ef_variadic_parameters.
SPECS = {
    'Rex_SysExt': dict(name='SysExt', flags=1, version='0.11', author='Rex.Rainbow',
        cnds=[(0,'PickAll',[OBJ],'cf_deprecated'),(1,'PickInverse',PICK,'cf_deprecated'),
              (2,'QuickPickByUID',PICK[:2],'cf_deprecated')],
        acts=[(0,'PickAll',[OBJ]),(1,'__PickByUID',PICK,'af_deprecated'),
              (2,'PickByPropCmp',[OBJ,combo('Property','UID|X|Y|Width|Height|Angle|Opacity'),CMP,anytype('Value'),RANGE],'af_deprecated'),
              (3,'SetGroupActive',[string('Group'),num('Active')]),(4,'SetLayerVisible',[anytype('Layer'),num('Visible')]),
              (5,'PickByUID',PICK[:2]),(7,'PickInverse',PICK),(11,'SwapPosByUID',[num('UID A'),num('UID B')])],
        exps=[(0,'Eval',[CODE],'any*'),(1,'ToHexString',[VALUE],'string'),(2,'ToDecimalMark',[VALUE],'string*'),
              (3,'String2ByteCount',[string('Input')],'number'),(4,'SubString',[string('Input'),*START_END],'string'),
              (5,'ToFixed',[VALUE],'string*'),(6,'ToPrecision',[VALUE],'string*'),(7,'ToFixedNumber',[VALUE],'number*'),
              (8,'Newline',[],'string*'),(11,'NormalRandom',[num('Mean'),num('Standard deviation')],'number'),
              (12,'NormalRandomApproximation',[num('Mean'),num('Standard deviation')],'number'),
              (21,'ReflectionAngle',[num('Input'),num('Normal')],'number'),(31,'RandomBase32',[num('Digits')],'string')]),
    'UT_MoblieKeyboard': dict(name='UT Mobile Keyboard',flags=1,dependency='controls.js',
        cnds=[(0,'HasSavedSettings',[]),(1,'IsLayout',[combo('Layout',LAYOUTS)]),
              (2,'IsLoadState',[combo('State','Ready|Failed|Loading')]),(3,'OnControlsLoaded',[],'cf_trigger')],
        acts=[(0,'SetEnabled',[combo('State',TOGGLE+'|Toggle')]),(1,'SetLanguage',[combo('Language','Chinese|English')]),
              (2,'SetButtonKey',[combo('Button',BUTTONS+'|C'),('KeybParam','Key'),string('Key code override')]),
              (3,'SetButtonEnabled',[combo('Button',BUTTONS+'|Dual pad|Android keyboard'),combo('State',TOGGLE)]),
              (4,'LoadSettingsData',[string('Settings')]),(5,'ClearSettingsData',[]),(6,'SetLayout',[combo('Layout',LAYOUTS)])],
        exps=[(0,'GetSettingsData',[],'string')]),
    'ValerypopoffJSPlugin': dict(name='ValerypopoffJS',flags=1,author='Valera Popov',version='0.6',
        props=[('Script files','')],
        cnds=[(0,'C2CompareFunctionReturnValue',[anytype('Value'),CMP,CALL,REST]),
              (5,'C2CompareAliasCallReturnValue',[anytype('Value'),CMP,ALIAS,REST]),
              (1,'C2CompareExecReturnWithParams',[anytype('Value'),CMP,CODE,REST]),
              (2,'CompareStoredReturnValue',[CMP,anytype('Value')]),(3,'AllScriptsLoaded',[]),
              (4,'CompareAliasValue',[ALIAS,CMP,anytype('Value')])],
        acts=[(0,'ExecuteJSWithParams',[CODE,REST]),(1,'CallJSfunction',[CALL,REST]),
              (2,'InitAlias',[string('Alias name'),string('JS')]),(3,'SetAlias',[ALIAS,anytype('Value')]),
              (4,'CallAlias',[ALIAS,REST])],
        exps=[(0,'StoredReturnValue',[],'any'),(1,'JSCodeValue',[CODE],'any*'),(2,'AliasValue',[ALIAS],'any'),
              (3,'AliasCallReturnValue',[ALIAS],'any*'),(4,'FunctionReturnValue',[CALL],'any*')]),
    'lgshake': dict(name='lg_Shake',behavior=True,flags=1,author='Luiz Gama',
        props=[('Initial state','Disabled|Enabled',1)],
        acts=[(0,'Shake',[num('Magnitude'),DURATION,combo('Mode','Reducing magnitude|Constant magnitude'),
                          combo('Enforce Position','Do not enforce position|Enforce position'),
                          combo('Shake axis','X,Y|Only X|Only Y')]),(1,'SetEnabled',[combo('State','Disabled|Enabled')])]),
    'lunarray_LiteTween': dict(name='LiteTween',behavior=True,
        props=[('Active on start','No|Yes|Ping pong|Loop|Flip flop'),('Tweened property',PROPS),
               ('Function','|'.join(LITE)),('Target','0,0'),('Target mode',ABS),('Duration',1),('Enforce',ENFORCE)],
        cnds=[(0,'IsActive',[TAG]),(1,'IsReversing',[TAG]),(2,'IsPlayingForward',[TAG]),
              (3,'CompareProgress',[CMP,VALUE,TAG]),(4,'OnThreshold',[CMP,VALUE,TAG],'cf_fake_trigger'),
              (5,'OnStart',[TAG],'cf_trigger'),(6,'OnReverseStart',[TAG],'cf_trigger'),
              (7,'OnEnd',[TAG],'cf_trigger'),(8,'OnReverseEnd',[TAG],'cf_trigger')],
        acts=[(0,'Start',[combo('Mode','Start|Resume|Ping pong|Loop|Flip flop'),combo('From','Initial|Current'),TAG]),
              (1,'Stop',[combo('Stop at','Current|Start|End'),TAG]),(2,'Reverse',[combo('From','Current|End'),TAG]),
              (3,'ProgressTo',[num('Progress'),TAG]),(4,'SetDuration',[DURATION,TAG]),(5,'SetEnforce',[combo('Mode',ENFORCE),TAG]),
              (6,'SetTarget',[combo('Property','X|Y|Angle|Opacity|Width|Height|Value'),combo('Mode',ABS),VALUE,TAG]),
              (7,'SetTweenedProperty',[combo('Property',PROPS),TAG]),(8,'SetEasing',[combo('Easing',LITE),TAG]),
              (9,'SetEasingParam',[combo('Easing',LITE),num('A'),num('P'),num('T'),num('S'),TAG]),
              (10,'ResetEasingParam',[TAG]),(11,'SetValue',[VALUE,TAG]),
              (12,'SetParameter',[combo('Property',PROPS),combo('Easing',LITE),string('Target'),DURATION,combo('Mode',ENFORCE),TAG])],
        exps=[(0,'State',[],'string*'),(1,'Progress',[],'number*'),(2,'Duration',[],'number*'),
              (3,'Target',[],'number*'),(4,'Value',[],'number*'),(5,'Tween',[*START_END,num('Progress'),num('Easing')],'number')]),
    'C2Extender': dict(name='C2Extender',flags=1,props=[('Max FPS',60)],
        cnds=[(0,'IsFullscreen',[]),(1,'IsWebView2',[]),(2,'IsNotFullscreen',[]),(3,'IsMaximized',[]),
              (4,'IsMinimized',[]),(5,'IsWindowVisible',[]),(6,'OnPreloadCompleted',[],'cf_trigger'),
              (7,'IsDevToolsEnabled',[]),(8,'IsNotFocused',[]),(9,'IsTransparentClickThrough',[]),
              (10,'IsClickThrough',[]),(11,'IsTransparentWindow',[]),(12,'IsWindowOverDesktopBorder',[])],
        acts=[(0,'SetMaxFPS',[num('FPS')]),(1,'RequestFullscreen',[combo('Mode','Centered|Crop|Scale outer|Letterbox|Integer letterbox|Scale inner')]),
              (2,'CancelFullscreen',[]),(3,'SetWindowSize',DIMENSIONS),
              (4,'SetWindowTitle',[string('Title')]),(5,'SetWindowPosition',[num('X'),num('Y')]),
              (6,'AddToPreload',[OBJ]),(7,'AddFromLayout',[('LayoutParam','Layout')]),(8,'StartPreload',[]),
              (9,'UnloadUnused',[]),(10,'ForceUnload',[OBJ]),(11,'HardDestroy',[OBJ]),(12,'SetSizeAndCenter',DIMENSIONS),
              (13,'DownloadBase64',[string('Data'),string('File name')]),
              (14,'SetRenderingQuality',[combo('Quality','Linear with mipmaps|Linear|Point')]),
              (15,'ForceGarbageCollection',[]),(16,'Close',[]),(17,'MaximizeWindow',[]),(18,'MinimizeWindow',[]),
              (19,'RestoreWindow',[]),(20,'HideWindow',[]),(21,'ShowWindowAction',[]),(22,'FocusWindow',[]),
              (23,'SetDevTools',ON_OFF),(24,'SetWindowMinSize',DIMENSIONS),(25,'EnableTransparentClickThrough',[]),
              (26,'DisableTransparentClickThrough',[]),(27,'ToggleClickThrough',[]),(28,'EnableTransparentWindow',[]),
              (29,'DisableTransparentWindow',[]),(30,'EnableClickThrough',[]),(31,'DisableClickThrough',[]),
              (32,'ShowTransparentInTaskbar',[]),(33,'HideTransparentFromTaskbar',[]),(34,'SetWindowTransparent',ON_OFF),
              (35,'SetTransparentAndClickThrough',ON_OFF),(36,'SetTaskbarHidden',[combo('Taskbar','Hide|Show')]),
              (37,'SetWindowX',[num('X')]),(38,'SetWindowResizable',ON_OFF),(39,'SetWindowIcon',[string('Path')]),
              (40,'SetWindowMaxSize',DIMENSIONS),(41,'SetWindowY',[num('Y')]),(42,'SetWindowWidth',[num('Width')]),
              (43,'SetWindowHeight',[num('Height')]),(44,'SetWindowOrigin',[combo('Origin',ORIGINS)])],
        exps=[(i,k,[],'number') for i,k in enumerate(('WindowWidth','WindowHeight','IsWebView2','MaxFPS','WindowX',
              'WindowY','DevicePixelRatio','PreloadProgress','VRAMUsage','RAMUsage','WBoxLeft','WBoxTop','WBoxRight',
              'WBoxBottom','IsMaximized','IsMinimized','IsDevToolsEnabled','DesktopWidth','DesktopHeight','WindowOrigin'))]
              +[(20,'WindowTitle',[],'string')]),
    'Globals': dict(name='Globals',acts=[(0,'LoadVariables',[string('JSON')]),(1,'ResetVariables',[])],
                    exps=[(0,'GetVariablesAsJSON',[],'string'),(1,'GetVariableNamesDebug',[],'string')]),
    'SkymenSFPlusPLus': dict(name='SpritefontPlus',flags=3390,texture=True,
        props=[('Character width',16),('Character height',16),('Character set',' ABCDEFGHIJKLMNOPQRSTUVWXYZ'),('Text','Text'),
               ('Scale',1),('Initial visibility','Visible|Invisible'),('Horizontal alignment',0),('Vertical alignment',0),
               ('Hotspot',HOTSPOTS),('Wrapping','Word|Character|None'),('Character spacing',0),('Line height',0),
               ('Width JSON',''),('Space width',-1),('Clamp','Yes|No')],
        cnds=[(0,'CompareText',[string('Text'),combo('Case','Ignore case|Case sensitive')])],
        acts=[(0,'SetScale',[num('Scale')]),(1,'SetText',[anytype('Text')]),(2,'SetCharacterWidth',[string('Characters'),num('Width')]),
              (3,'SetCharacterSpacing',[num('Spacing')]),(4,'SetLineHeight',[num('Height')]),(5,'AppendText',[anytype('Text')]),
              (6,'SetHorAl',[VALUE]),(7,'SetVerAl',[VALUE]),(8,'SetAl',[num('Horizontal'),num('Vertical')]),
              (9,'SetWrap',[combo('Wrapping','Word|Character|None')]),(10,'SetCharacterWidthFromArray',[string('JSON')]),(11,'Redraw',[]),
              (12,'SetClamp',[combo('Clamp','Yes|No')]),(13,'SetEffect',[combo('Blend mode',BLENDS)]),
              (14,'SetCharPos',[string('JSON')]),(15,'LoadFromObject',[OBJ]),(16,'SetHotspot',[combo('Hotspot','Top-left|Center')]),
              (17,'LoadURL',[string('URL'),combo('Cross-origin','Anonymous|None'),num('Character width'),num('Character height')])],
        exps=[(0,'Text',[],'string'),(1,'CharacterWidth',[],'number*'),(11,'CharPos',[],'string')]+
             [(i,k,[],'number') for i,k in enumerate(('CharacterHeight','CharacterScale','CharacterSpacing','LineHeight',
                                                     'TextWidth','TextHeight','FullTextWidth','HAlign','VAlign'),2)]),
    'ValerypopoffEase': dict(name='Valerypopoff Ease',flags=1,
        cnds=[(0,'InProgress',[SETTER,REST]),(1,'OnFinished',[SETTER,REST],'cf_trigger'),
              (2,'Paused',[SETTER,REST]),(3,'OnTicked',[SETTER,REST],'cf_trigger')],
        acts=[(0,'Ease',[SETTER,*START_END,DURATION,combo('Easing',EASE),combo('Come back',NO_YES),REST]),
              (1,'Terminate',[SETTER,REST]),(2,'TerminateAll',[]),(3,'Pause',[SETTER,REST]),(4,'Resume',[SETTER,REST]),
              (5,'SetCustomConstruct',[string('Name')]),(6,'SetCustomJS',[CODE]),
              (7,'EaseByName',[SETTER,*START_END,DURATION,anytype('Easing'),combo('Come back',NO_YES),REST]),
              (8,'EasePhysics',[SETTER,*START_END,DURATION,combo('Easing',EASE[25:34]),combo('Come back',NO_YES),
                                num('Amplitude'),num('Amplitude time'),REST])],
        exps=[(0,'CurrentValue',[SETTER],'number*'),(1,'TimeProgress',[SETTER],'number*'),
              (2,'FinishedParam',[num('Index')],'any'),(3,'TickedParam',[num('Index')],'any'),
              (4,'TickedValue',[],'number'),(5,'TickedTimeProgress',[],'number')]),
    'SkymenSFPPP': dict(name='SpritefontDeluxe',behavior=True,
        props=[('Refresh mode','Auto|Manual'),('Refresh rate',1),('Magnitude',1),('Animation offset',0),('Speed',1),
               ('Typewriter parameters',''),('Easing','|'.join(FONT_EASE))],
        cnds=[(0,'OnLetterTyped',[],'cf_trigger'),(1,'IsTyping',[]),(2,'OnTypewriterStart',[],'cf_trigger'),
              (3,'OnTypewriterStop',[],'cf_trigger'),(4,'OnTypewriterPause',[],'cf_trigger'),
              (5,'OnTypewriterResume',[],'cf_trigger'),(6,'IsPaused',[])],
        acts=[(0,'Typewrite',[string('Text')]),(1,'SetText',[string('Text')]),(2,'SkipTypewriter',[combo('Mode','Skip|Skip to pause')]),
              (3,'PauseTypewriter',[]),(4,'ResumeTypewriter',[]),(5,'SetTypewriterEasing',[combo('Method',FONT_EASE)]),
              (6,'SetTypewriterParams',[string('Parameters')]),(7,'SetRefreshMode',[combo('Mode','Auto|Manual')]),
              (8,'SetRefreshRate',[VALUE]),(9,'SetDefaultMagnitude',[VALUE]),(10,'SetDefaultSpeed',[VALUE]),(11,'SetAnimationOffset',[VALUE])],
        exps=[(0,'LastLetterIndex',[],'number'),(1,'TextToArray',[string('Text')],'string'),(2,'TextToParsed',[string('Text')],'string'),
              (3,'DefaultMagnitude',[],'number'),(4,'DefaultSpeed',[],'number'),(5,'DefaultAnimationOffset',[],'number'),
              (6,'TypewriterParams',[],'string'),(7,'TypewriterEasing',[],'string')]),
    'Tween': dict(name='Tween',behavior=True,
        cnds=[(0,'isTweening',[]),(1,'onEnd',[],'cf_trigger')],
        acts=[(0,'setupTween',[combo('Curve',TWEEN),*START_END,*TWEEN_END]),(1,'stop',[]),(2,'unpause',[]),
              (3,'reverse',[]),(4,'restart',[]),(5,'setupBezier',[*START_END,num('Control A'),num('Control B'),*TWEEN_END]),
              (6,'setupBezierUnit',[num('Control A'),num('Control B'),*TWEEN_END]),(7,'setupBezierCtrlStart',[VALUE]),
              (8,'setupBezierCtrlEnd',[VALUE])],
        exps=[(0,'currentValue',[],'number'),(1,'progress',[],'number'),(2,'getValueAtTime',[num('Time')],'number')])
}


PARAM_TYPES = {'NumberParam':0,'StringParam':1,'ComboParam':3,'ObjectParam':4,'LayoutParam':6,
               'AnyTypeParam':7,'CmpParam':8,'KeybParam':9,'VariadicParams':13}
PARAMETERS = {(key,kind,fn):params for key,spec in SPECS.items() for kind in ('acts','cnds')
              for _,fn,params,*_ in spec.get(kind,[])}


def parameter_issue(key,kind,fn,values):
    """Reject a different add-on ABI even if the method name is unchanged."""
    params = PARAMETERS.get((key,kind,fn))
    if params is None:  # Common ACE supplied by Construct itself.
        return
    if len(params)!=len(values):
        return f'参数数量为 {len(values)}，兼容定义需要 {len(params)} 项'
    for pos,(declared,item) in enumerate(zip(params,values),1):
        typ,label,*choices = declared
        if not isinstance(item,list) or not item or item[0]!=PARAM_TYPES[typ]:
            return f'第 {pos} 项 {label} 与兼容定义 {typ} 的类型不符'
        if typ=='ComboParam' and (len(item)!=2 or type(item[1]) is not int or not 0<=item[1]<len(choices[0])):
            return f'第 {pos} 项 {label} 的选项下标超出范围 0 到 {len(choices[0])-1}'


def metadata(key):
    """Project XML and editor declarations share the same IDs, parameter order and properties."""
    spec = SPECS[key]
    meta = dict(name=spec['name'], author=spec.get('author','C2Recover'),version=spec.get('version','1.0'),
                flags=spec.get('flags',0),props=[],compat=True)
    if not spec.get('behavior'):
        meta['type'] = 'world' if spec.get('texture') else 'object'
    for name,default,*_ in spec.get('props',[]):
        if isinstance(default,str) and '|' in default:
            meta['props'].append([5,name,default.split('|')])
        else:
            meta['props'].append([2 if isinstance(default,str) else 1,name])
    for kind in ('acts','cnds'):
        meta[kind] = {fn:[ident,fn,[[i,p[1]] for i,p in enumerate(params)]]
                      for ident,fn,params,*_ in spec.get(kind,[])}
    meta['exps'] = [fn for _,fn,*_ in spec.get('exps',[])]
    return meta


def add_builtin(db):
    for key,spec in SPECS.items():
        db['behaviors' if spec.get('behavior') else 'plugins'][key] = metadata(key)


def declarations(key,available=None):
    """Emit only built-in editor definitions. Do not interpolate any game text into them."""
    spec = SPECS[key]
    meta = metadata(key)
    settings = {field:meta[field] for field in ('name','author','version','flags')}
    settings.update(id=key,description=spec['name']+' (C2Recover compatibility)',category='General')
    settings['help url'] = ''
    if not spec.get('behavior'):
        settings.update(type=meta['type'],rotatable=bool(spec.get('texture')))
    if spec.get('texture'):
        settings['defaultimage'] = 'font.png'
    if spec.get('dependency'):
        settings['dependency'] = spec['dependency']
    kind = 'Behavior' if spec.get('behavior') else 'Plugin'
    q = json.dumps
    lines = ['function Get'+kind+'Settings(){return '+q(settings)+';}']
    for group,category in [('cnds','Condition'),('acts','Action'),('exps','Expression')]:
        for ident,fn,params,*flags in spec.get(group,[]):
            if available is not None and fn not in available[group]:
                continue
            for t,label,*choices in params:
                if choices:
                    lines.extend('AddComboParamOption('+q(choice)+');' for choice in choices[0])
                lines.append('Add'+t+'('+q(label)+','+q(fn)+');')
            flag = flags[0] if flags else '0'
            if group=='exps':
                flag = 'ef_return_'+flag.rstrip('*')+(' | ef_variadic_parameters' if flag.endswith('*') else '')
                if key=='Rex_SysExt' and fn=='Eval':
                    flag += ' | ef_deprecated'
                args = [fn,spec['name'],fn,fn]
            else:
                display = fn+' '+', '.join('{...}' if param==REST else '{%d}'%i for i,param in enumerate(params))
                args = [fn,spec['name'],display.strip(),fn,fn]
            lines.append('Add'+category+'('+str(ident)+','+flag+','+','.join(map(q,args))+');')
    lines.append('ACESDone();')
    props = []
    if spec.get('texture'):
        props.append('new cr.Property(ept_link,"Sprite font","Edit","Edit texture","firstonly")')
    for (label,default,*choice),p in zip(spec.get('props',[]),meta['props']):
        typ = {1:'float',2:'text',5:'combo'}[p[0]]
        args = [label,default,label]
        if p[0]==5:
            args[1] = p[2][choice[0] if choice else 0]
            args.append(default)
        props.append('new cr.Property(ept_'+typ+','+','.join(map(q,args))+')')
    lines.append('var property_list=[\n'+',\n'.join(props)+'\n];')
    lines.append(IDE.replace('@TYPE@','Behavior' if spec.get('behavior') else 'Object'))
    if spec.get('texture'):
        lines.append(FONT_EDITOR)
    return '\n'.join(lines)+'\n'


IDE = '''function CreateIDE@TYPE@Type(){ return new IDE@TYPE@Type(); }
function IDE@TYPE@Type(){}
IDE@TYPE@Type.prototype.CreateInstance = function(instance){ return new IDEInstance(instance,this); };
function IDEInstance(instance, type){
    this.instance=instance;
    this.type=type;
    this.properties={};
    for(var i=0;i<property_list.length;i++){
        var item=property_list[i];
        this.properties[item.name]=item.initial_value;
    }
}
IDEInstance.prototype.OnCreate=IDEInstance.prototype.OnInserted=IDEInstance.prototype.OnDoubleClicked=
IDEInstance.prototype.OnPropertyChanged=IDEInstance.prototype.OnTextureEdited=IDEInstance.prototype.OnRendererInit=
IDEInstance.prototype.Draw=IDEInstance.prototype.OnRendererReleased=function(){};'''

# Editor preview only. The full glyph renderer and typewriter come from the source export.
FONT_EDITOR = r'''IDEInstance.prototype.OnCreate=function(){
    this.instance.SetHotspot(GetHotspot(this.properties['Hotspot']));
};
IDEInstance.prototype.OnInserted=function(){ this.instance.SetSize(new cr.vector2(200,40)); };
IDEInstance.prototype.OnDoubleClicked=function(){ this.instance.EditTexture(); };
IDEInstance.prototype.OnPropertyChanged=function(k){
    if(k==='Sprite font') this.OnDoubleClicked();
    if(k==='Hotspot') this.OnCreate();
};
IDEInstance.prototype.OnRendererInit=function(r){ r.LoadTexture(this.instance.GetTexture()); };
IDEInstance.prototype.OnRendererReleased=function(r){ r.ReleaseTexture(this.instance.GetTexture()); };
IDEInstance.prototype.Draw=function(r){
    var p=this.properties, inst=this.instance, tex=inst.GetTexture();
    if(!tex || !p.Text) return;
    var img=tex.GetImageSize(), size=inst.GetSize(), box=inst.GetBoundingQuad();
    var cw=p['Character width'], ch=p['Character height'], scale=p.Scale;
    if(!(cw>0 && ch>0 && scale>0 && img.x>=cw && img.y>=ch)) return;
    var cols=Math.floor(img.x/cw), rows=Math.floor(img.y/ch), w=cw*scale, h=ch*scale;
    var dx=w+p['Character spacing'], dy=h+p['Line height'], charset=p['Character set'];
    var lines=String(p.Text).replace(/\r\n?/g,'\n').split('\n'), parts=[];
    var width=Math.max(1,Math.floor((size.x+p['Character spacing'])/Math.max(0.01,dx)));
    for(var j=0;j<lines.length;j++){
        var line=lines[j];
        while(p.Wrapping!=='None' && line.length>width){
            var cut=p.Wrapping==='Word'?line.lastIndexOf(' ',width):width;
            if(cut<1) cut=width;
            parts.push(line.substring(0,cut));
            line=line.substring(cut+(line.charAt(cut)===' '?1:0));
        }
        parts.push(line);
    }
    r.SetTexture(tex);
    var a=inst.GetAngle(), c=Math.cos(a), s=Math.sin(a), q=new cr.quad();
    var y=Math.max(0,size.y-parts.length*dy)*p['Vertical alignment']/100;
    for(var row=0;row<parts.length;row++,y+=dy){
        if(y+h>size.y+0.001) break;
        var text=parts[row], x=Math.max(0,size.x-text.length*dx+p['Character spacing'])*p['Horizontal alignment']/100;
        for(var i=0;i<text.length && x+w<=size.x+0.001;i++,x+=dx){
            var idx=charset.indexOf(text.charAt(i));
            if(idx<0 || idx>=cols*rows) continue;
            var u=idx%cols*cw/img.x, v=Math.floor(idx/cols)*ch/img.y;
            q.tlx=box.tlx+c*x-s*y; q.tly=box.tly+s*x+c*y;
            q.trx=q.tlx+c*w; q.try_=q.tly+s*w;
            q.blx=q.tlx-s*h; q.bly=q.tly+c*h;
            q.brx=q.blx+c*w; q.bry=q.bly+s*w;
            r.Quad(q,inst.GetOpacity(),new cr.rect(u,v,u+cw/img.x,v+ch/img.y));
        }
    }
};'''
