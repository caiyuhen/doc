export default async ({ slidep, fs }) => {
  const deck = await slidep.open('吉利面试_车机健康产品设计.pptx');
  const names = ['23.slide', '24.slide', '25.slide', '26.slide', '27.slide'];
  for (const name of names) {
    const { pageIndex, slideCount } = await deck.page.append({ dslFile: 'slides/' + name });
    const receipt = JSON.stringify({ source: name, pageIndex, slideCount });
    fs.appendFileSync('write-progress.jsonl', receipt + '\n');
    console.log(receipt);
  }
};
