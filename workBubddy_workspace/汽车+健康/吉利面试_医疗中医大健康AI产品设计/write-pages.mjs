export default async ({ slidep, fs }) => {
  const deck = await slidep.open('D:/d/workBubddy_workspace/汽车+健康/吉利面试_医疗中医大健康AI产品设计/吉利面试_医疗中医大健康AI产品设计.pptx');
  const names = ['24.slide', '25.slide', '26.slide'];
  for (const name of names) {
    const { pageIndex, slideCount } = await deck.page.append({
      dslFile: 'D:/d/workBubddy_workspace/汽车+健康/吉利面试_医疗中医大健康AI产品设计/slides/' + name,
    });
    console.log(JSON.stringify({ source: name, pageIndex, slideCount }));
  }
  return { written: names.length };
};
