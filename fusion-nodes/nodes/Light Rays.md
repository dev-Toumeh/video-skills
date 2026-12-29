What it's for: generate Resolve FX light rays.
Purposes: Glow, light and shadow

## Light Rays (video 291, 9:23)

From the video:
- On moving footage, a fixed ray origin makes the rays drift away from the lights. The demo tracks a light and connects Position to the tracker's position.
- Source Regions and Rays Alone views help isolate the source selection and generated rays. Raising the source threshold reduces unwanted bloom.
- Alpha Masks Light Sources uses the input image's alpha. The demo copies a Rectangle's alpha into the footage through Channel Boolean to restrict which lights generate rays.
- Shimmer adds moving noise to the source regions. Atmosphere adds noise over the rays, but that atmosphere does not follow the tracker or camera, so moving shots can look wrong.
- Keep Shape of Source preserves source shapes at the ray ends. The speaker also suggests the CCD bloom modes for light-wrap effects.
- White colourization retains the source colours. Source Recovery can bring back detail in lights blown out by the effect.

For our comps:
- Untested: restrict rays to a rendered highlight's alpha rather than letting bright satellite details generate rays.
- Untested: connect the ray origin to a moving screen position if used over a moving map render; test the atmosphere separately.
