import sys,glob
from PIL import Image
fs=sys.argv[2:];out=sys.argv[1]
ims=[Image.open(f).resize((640,906)) for f in fs];cols=min(len(ims),3);rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(640*cols+10*(cols-1),906*rows+10*(rows-1)),'#888')
for i,im in enumerate(ims):S.paste(im,((i%cols)*650,(i//cols)*916))
S.save(out,quality=85)
