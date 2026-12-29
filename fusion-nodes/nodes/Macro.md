What it's for: package tools with selected exposed controls.
Purposes: Organizing nodes (groups, macros, routers)

## Macro (video 345, 7:54)

From the video:
- Combines one or more tools into a reusable tool with a chosen set of user-facing controls. There is no single generic Macro node to add from search.
- The demo builds a silhouette from Channel Boolean and Invert Color. Unrestricted inversion loses the intended alpha; feeding the silhouette into Invert Color's effects mask restores the intended result.
- Select the source tools and choose Create Macro. The editor lists controls separately for each internal tool.
- Expose the first tool's external input and the final tool's output. Internal connections do not need extra exposed sockets; the demo also avoids adding a second effects-mask input.
- Checked controls appear in the macro Inspector. They can be renamed, given defaults, and, for sliders, assigned minimum and maximum values.
- Common controls are optional too. The demo chooses blend, channel processing, motion blur and comments from the final tool rather than duplicating them from both tools.
- Saving the named macro in the macros folder makes it available in tool search. The demo adds a fresh instance and checks its RGB controls and alpha.
- The Macro menu can reopen the saved definition for editing and saving changes.

For our comps:
- Our project keeps editable stacks as groups; use a macro when a small, deliberate set of exposed controls is wanted.
- Untested: a finished label or highlight macro could expose text, colour and timing while hiding repetitive internal controls.
- When saving a .setting template, check exposed inputs and output as well as the controls. Add a fresh instance to check a saved change, as the project skill requires.
