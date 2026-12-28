// C++와 파이썬 중에서 고르기. 고른 언어는 다음 문제에서도 그대로예요
const lang=l=>{document.querySelectorAll('#s8 .cpp,#s8 .py').forEach(e=>e.hidden=!e.classList.contains(l));document.querySelectorAll('.lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===l))};
document.querySelectorAll('.lang button').forEach(b=>b.onclick=()=>{lang(b.dataset.l);try{localStorage.setItem('lang',b.dataset.l)}catch(e){}});
try{if(localStorage.getItem('lang')==='py')lang('py')}catch(e){}
$('copy').onclick=async()=>{const t=document.querySelector('#s8 div:not([hidden])>pre code').textContent;let ok=true;try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();ok=document.execCommand('copy');a.remove()}
 $('copy').textContent=ok?'복사했어요!':'복사가 안 돼요. 직접 선택해 주세요';setTimeout(()=>$('copy').textContent='코드 복사하기',2000)};
