What it's for: outline shapes and animate travelling line fragments.
Purposes: Transitions and reveals · Shapes and lines

## sOutline (video 197, 5:48)

From the video:
- Converts a shape or merged collection into outlines. After sMerge, it changes the line thickness for all incoming shapes together.
- Shortening the outline length exposes separate segments; animating Position moves those segments around the shapes.
- It has no colour control. The demo uses sBoolean with replacement styling to give the combined shape result a single colour.
- The demo animates Position beyond one turn and adds motion blur for a set of travelling outline fragments.

For our comps:
- Write-on: key **Length** from 0 to 1 with **Position** fixed; for travelling fragments, shorten Length and animate Position.
- Our railway branches can share outline treatment before sRender; keep the source routes editable.
- Untested: a short animated outline segment could make a travelling route accent. Keep it separate from the existing continuous running-light template.
- Keep colour control upstream or in a separate styling stage; sOutline itself does not supply it.
