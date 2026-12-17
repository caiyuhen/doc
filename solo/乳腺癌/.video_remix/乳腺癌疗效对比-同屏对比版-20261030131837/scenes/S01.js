var SEQ = [[100, 40, 6, 0], [100, 62, 40, 26], [100, 74, 56, 42], [100, 102, 88, 74]];
var ANCHOR = [6, 12];
var MID = 'rgba(238,244,248,0.10)';
var ACC = '#3ee0a6';

tl.fromTo('.vd-hdr', {opacity:0, y:-14}, {opacity:1, y:0, duration:.7, ease:'expo.out', immediateRender:false}, 0);
tl.fromTo('.vd-tl', {opacity:0, y:16}, {opacity:1, y:0, duration:.45, ease:'expo.out', immediateRender:false}, 0);

for (var i = 0; i < 4; i++) {
  var cell = '#S01-cell-' + (i + 1);
  var val = '#S01-val-' + (i + 1);
  var card = cell + ' .vd-card';
  tl.fromTo(cell, {opacity:0, y:16}, {opacity:1, y:0, duration:.7, ease:'expo.out', immediateRender:false}, .12 * i);
  tl.set(val, {textContent:SEQ[i][0]}, 0);
  tl.fromTo(val, {textContent:SEQ[i][0]}, {textContent:SEQ[i][1], duration:6, ease:'none', snap:{textContent:1}, immediateRender:false}, 0);
  tl.fromTo(val, {textContent:SEQ[i][1]}, {textContent:SEQ[i][2], duration:6, ease:'none', snap:{textContent:1}, immediateRender:false}, 6);
  tl.fromTo(val, {textContent:SEQ[i][2]}, {textContent:SEQ[i][3], duration:6, ease:'none', snap:{textContent:1}, immediateRender:false}, 12);
  tl.fromTo(card, {borderColor:MID}, {borderColor:ACC, duration:.24, ease:'power2.out', yoyo:true, repeat:1, immediateRender:false}, ANCHOR[0]);
  tl.fromTo(card, {borderColor:MID}, {borderColor:ACC, duration:.24, ease:'power2.out', yoyo:true, repeat:1, immediateRender:false}, ANCHOR[1]);
}

tl.fromTo('#S01-rail-fill', {scaleX:0}, {scaleX:1, duration:18, ease:'none', immediateRender:false}, 0);
tl.fromTo('#S01-knob', {x:0}, {x:1728, duration:18, ease:'none', immediateRender:false}, 0);
tl.fromTo('#S01-week', {textContent:0}, {textContent:12, duration:18, ease:'none', snap:{textContent:1}, immediateRender:false}, 0);