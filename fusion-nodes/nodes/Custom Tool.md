What it's for: process image channels with expressions.
Purposes: Combining layers and alpha

## Custom Tool (video 352, 12:14)

From the video:
- Accepts three image inputs, a matte and an effects mask. Expressions can process individual colour, alpha and available auxiliary channels.
- In expressions, r1 means red from image one; r2 means red from image two. Using r1 in each colour channel makes a greyscale image from that red channel.
- c1 means the current channel from image one, so the same expression can be copied across channels. The demo uses c1*n1 as a gain controlled by Number 1; that number starts at zero.
- Number and point controls can drive expressions; p1x reads Point 1's X value. Configure hides unused controls and renames their visible labels.
- The demo uses c1*c2, then (c1*c2)+(c3*(1-c2)), to combine footage through a text image. Adding n1 to the first term controls brightness inside that text region.
- Evaluation runs through Setup, then Intermediate, then Channels. Setup expressions operate once per frame; Intermediate expressions operate per pixel. Channel formulas refer to them with s1 and i1, respectively.
- In Setup, time/190 makes a ramp over the demo's 190-frame comp. Referencing s1 in the channel formula fades the result over time without keyframes.

For our comps:
- Untested: use only when a needed image operation cannot be expressed clearly with existing nodes; the evaluation order matters for performance and results.
- Untested: a time-based setup expression could drive a rendered graphic's brightness, but its range must match the comp. Keep our working counter and TimeStretcher loop templates for their existing jobs.
