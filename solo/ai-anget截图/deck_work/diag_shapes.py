import pptx, sys
path = r"维塔大模型_medAg_标书模板介绍.pptx"
prs = pptx.Presentation(path)
SW, SH = prs.slide_width, prs.slide_height
idx = int(sys.argv[1]) if len(sys.argv) > 1 else 15
slide = prs.slides[idx-1]
print(f"=== Slide {idx} shapes ({len(slide.shapes)} total, W={SW/914400:.4f}, H={SH/914400:.4f}")
print(f"SAFE right={12.783}, SAFE bottom={6.95}")
for i, s in enumerate(slide.shapes, 1):
    x = s.left/914400; y=s.top/914400; w=s.width/914400; h=s.height/914400
    name = getattr(s, 'name', f'Shape{i}')
    text = ""
    if s.has_text_frame:
        text = s.text_frame.text[:32].replace("\n", " | ")
    or_ = ""
    if x+w > 12.783+0.02: or_ += f"  [RIGHT {x+w-12.783:+.3f}"
    if y+h > 6.95+0.02: or_ += f"  [BOTTOM {y+h-6.95:+.3f}"
    if x < 0.53: or_ += f"  [LEFT {x-0.55:+.3f}"
    print(f"{i:3d} | pos({x:6.3f},{y:6.3f}) size({w:5.3f}x{h:5.3f}) rb=({x+w:6.3f},{y+h:6.3f}) {name} {or_}  {text}")
