// A three-item, in-memory illustration of AC-06. No network needed.
const find = selector => document.querySelector(selector);
const en = document.documentElement.lang === 'en';
const local = (zh, english) => en ? english : zh;
const examples = [
  ['A1',local('整理需求','Define scope'),'09:10','#ffe69e'],
  ['B',local('实现接口','Implement UI'),'11:20','#d0e8de'],
  ['A2',local('验证交付','Verify results'),'15:40','#e0defb']
];
let oldest = false;
function renderDemo(){
  const term = find('#filter').value.trim().toLowerCase();
  const matches = examples.filter(([id,name])=>(id+' '+name).toLowerCase().includes(term));
  if(!oldest) matches.reverse();
  find('#sort').setAttribute('aria-pressed',String(oldest));
  find('#sort span').textContent=oldest?local('最早优先','Oldest first'):local('最新优先','Newest first');
  find('#list').replaceChildren(...matches.map(([id,name,time,color])=>{
    const item=document.createElement('li');
    const badge=document.createElement('b');
    badge.textContent=id;
    badge.style.background=color;
    const stamp=document.createElement('time');
    stamp.textContent=time;
    item.append(badge,document.createTextNode(name),stamp);
    return item;
  }));
  if(!matches.length) find('#list').textContent=local('没有匹配任务','No matches');
}
find('#sort').onclick=()=>{oldest=!oldest;renderDemo()};
find('#filter').oninput=renderDemo;
find('#reset').onclick=()=>{oldest=false;find('#filter').value='';renderDemo()};
renderDemo();

const prompts = en ? [
  ['Copy engineering-template/ai-native-engineering into my Codex skills directory ($CODEX_HOME/skills, normally ~/.codex/skills). Include hidden files. Stop on conflicts. Do not change global settings.', 'Use this once from the downloaded repository. Skip it if you extracted the Skill ZIP.'],
  ['$ai-native-engineering Start an English project in this folder. Build a task list in HTML, Python and SQLite. Reject blank titles and keep tasks after refresh. Delegate verification to one QA. Lead reviews the evidence.', 'In a new folder. Expect docs/README.md and the first four documents under docs/specs/.'],
  ['Add a title filter. Ignore case and surrounding whitespace. Clearing the input must restore the list. Only test this change.', 'In the same project. No reinstall or new Skill needed.']
] : [
  ['请把 engineering-template/ai-native-engineering 整个目录复制到我的 Codex 技能目录（$CODEX_HOME/skills，默认 ~/.codex/skills）。保留隐藏文件，遇到同名文件先停止，不修改全局配置。','在下载好的仓库里发送。已解压独立 Skill 包可以跳过。'],
  ['$ai-native-engineering 在当前目录初始化中文项目。用 HTML、Python 和 SQLite 做任务清单，拒绝空标题，刷新后保留任务。委派一名 QA 做验证，最后由 Lead 验收。','在新项目里发送。完成后从 docs/README.md 进入第一轮四份文档。'],
  ['增加按标题筛选。忽略大小写和首尾空格，清空输入恢复全部任务。只验证这一轮的变化。','在同一个项目里直接说，不必再次安装或切换 Skill。']
];
let timer;
function selectPrompt(index){
  clearTimeout(timer);
  [...find('#prompts').children].forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));
  find('#command').textContent=prompts[index][0];
  find('#note').textContent=prompts[index][1];
  find('#copy').textContent=local('复制指令','Copy prompt');
}
[...find('#prompts').children].forEach((b,i)=>b.onclick=()=>selectPrompt(i));
selectPrompt(1);
find('#copy').onclick=async()=>{
  try{
    await navigator.clipboard.writeText(find('#command').textContent);
    find('#copy').textContent=local('已复制','Copied');
  }catch{
    window.getSelection().selectAllChildren(find('#command'));
    find('#copy').textContent=local('已选中，请手动复制','Selected. Copy manually.');
  }
  clearTimeout(timer);
  timer=setTimeout(()=>find('#copy').textContent=local('复制指令','Copy prompt'),2500);
};

const keys=['001-create','002-search','003-sort'];
const names=local(['新增任务','按标题筛选','切换创建顺序'],['Create tasks','Filter titles','Sort tasks']);
const files=['spec','plan','tasks','acceptance'];
const labels=local(['需求规格','技术方案','开发任务','验收记录'],['Spec','Plan','Tasks','Acceptance']);
let active=2, page=3;
function buttons(element,values,select){
  values.forEach((label,i)=>{
    const b=document.createElement('button');
    b.textContent=label;
    b.onclick=()=>{select(i);updateReader()};
    element.append(b);
  });
}
buttons(find('#iterations'),names.map((name,i)=>keys[i].slice(0,3)+'  /  '+name),i=>active=i);
buttons(find('#pages'),labels,i=>page=i);
find('#tree').textContent=['docs/','├─ README.md','└─ specs/','   ├─ _template.md',...keys.map((id,i)=>
  '   '+(i===2?'└':'├')+'─ '+id+'/\n'+files.map((f,j)=>
  '   '+(i===2?' ':'│')+'  '+(j===3?'└':'├')+'─ '+f+'.md').join('\n'))].join('\n');
function updateReader(){
  const path=keys[active]+'/'+files[page]+'.md';
  [...find('#iterations').children].forEach((b,i)=>b.setAttribute('aria-pressed',String(i===active)));
  [...find('#pages').children].forEach((b,i)=>b.setAttribute('aria-pressed',String(i===page)));
  find('#filename').textContent=path;
  find('#raw').href='examples/TaskBoard/docs/specs/'+path;
  find('#reader').innerHTML = casePages[en?'en':'zh'][path];
  find('#reader').scrollLeft=0;
}
find('#inspect').onclick=()=>{active=2;page=3;updateReader()};
updateReader();
