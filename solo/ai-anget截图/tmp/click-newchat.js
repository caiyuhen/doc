JSON.stringify((() => {
  const b = Array.from(document.querySelectorAll('button')).find(x => x.textContent.includes('新建对话'));
  if (b) { b.click(); return 'clicked'; }
  return 'not found';
})())
