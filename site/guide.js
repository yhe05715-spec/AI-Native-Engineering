// A three-item, in-memory illustration of AC-06. No network needed.
const find = selector => document.querySelector(selector);
const en = document.documentElement.lang === 'en';
const local = (zh, english) => en ? english : zh;
const examples = [
  ['A1',local('整理需求','Define scope'),'09:10','#ffe69e'],
  ['B',local('实现接口','Build endpoint'),'11:20','#d0e8de'],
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

const skillUrl = find('#skill-source').href;
const prompts = en ? [
  [`$skill-installer Install the ai-native-engineering Skill from the GitHub link below. If it is already installed, keep the existing files and report the conflict.\n${skillUrl}`,
    'Send once in Codex, then restart Codex to discover the Skill.'],
  ['$ai-native-engineering My idea is a task list in HTML, Python and SQLite that rejects blank titles and keeps tasks after refresh. Discuss the approach with me first. Wait for my explicit approval before creating the iteration files or implementing anything.',
    'Use this to discuss the idea with LeaderAgent.'],
  ['I approve the approach we discussed. Initialize an English project in this empty folder, create the iteration records, and implement the approved plan. I authorize delegation to DeveloperAgent and QaAgent. Please verify the experience after QA passes.',
    'Send after agreeing on the plan. Follow progress in docs/README.md.'],
  ['I’d like to filter tasks by title, ignoring case and surrounding whitespace. Clearing the input should restore the full list. Let’s agree on the approach before implementation.',
    'Send in the same project to discuss a new iteration.']
] : [
  [`$skill-installer 请从下面的 GitHub 链接安装 ai-native-engineering Skill。如果已有同名安装，请保留现有文件并报告冲突。\n${skillUrl}`,
    '在 Codex 发送一次。重启 Codex 后即可找到 Skill。'],
  ['$ai-native-engineering 我想用 HTML、Python 和 SQLite 做任务清单，拒绝空标题，刷新后保留任务。这轮只讨论方案，等我明确确认后再建档和开发。',
    '用这条指令和 LeaderAgent 讨论想法。'],
  ['我确认刚刚讨论的方案，授权委派 DeveloperAgent 和 QaAgent。请在这个空目录初始化中文项目，建档并按确认的方案开发。QA 通过后请亲自验证体验。',
    '确认方案后发送，从 docs/README.md 台账跟踪本轮进度。'],
  ['我想按标题筛选任务，忽略大小写和首尾空格，清空输入后恢复全部任务。先确认方案，再开始实现。',
    '在同一个项目里发送，讨论下一轮迭代。']
];
let timer;
function selectPrompt(index){
  clearTimeout(timer);
  [...find('#prompts').children].forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));
  find('#command').textContent=prompts[index][0];
  find('#note').textContent=prompts[index][1];
  find('#copy').textContent=local('复制指令','Copy prompt');
  find('#copy-status').textContent='';
}
[...find('#prompts').children].forEach((b,i)=>b.onclick=()=>selectPrompt(i));
selectPrompt(0);
find('#copy').onclick=async()=>{
  let status;
  try{
    await navigator.clipboard.writeText(find('#command').textContent);
    status=local('已复制','Copied');
  }catch{
    window.getSelection().selectAllChildren(find('#command'));
    status=local('已选中，请手动复制','Selected. Copy manually.');
  }
  find('#copy').textContent=status;
  find('#copy-status').textContent=status;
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
