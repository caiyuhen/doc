$tmpDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$t = Get-Content -Raw (Join-Path $tmpDir 'paper.txt') -Encoding UTF8
$b64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($t))
$js = @"
var ta=document.querySelector('textarea[placeholder^="粘贴论文全文"]');
if(!ta){var tas=document.querySelectorAll('textarea');ta=tas[tas.length-1];}
if(!ta){ta=document.querySelector('[contenteditable=true]');}
ta.value = atob('$b64');
ta.dispatchEvent(new Event('input',{bubbles:true}));
ta.dispatchEvent(new Event('change',{bubbles:true}));
JSON.stringify({found:!!ta,len:ta.value.length});
"@
$jsb64 = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($js))
agent-browser eval -b $jsb64
