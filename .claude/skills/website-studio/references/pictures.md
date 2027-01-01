# Pictures and clips made from the site

Wallpapers, share cards, greeting cards, banners and short clips, made from the finished
site so they match it. Ask for size, use, and whether the name goes on it.

## Which way
| Way | When |
|---|---|
| Capture the live scene | The site's own view is the picture. Fast, always on brand |
| Rebuild it in Blender | A new idea (the name as an object), or light richer than a browser draws |
| Draw over a capture | Share cards and greetings: capture first, then logo and words in 2D |

For a "more creative" version, change the IDEA, not the filter: make the name or product part
of the site's world. Keep the first version; the owner may want both.

## Capture the live scene
1. Stop the page's clock and step the scene by hand, so the exact frame can be chosen (an
   animal mid-leap, a light beam clear of the subject).
2. Render at 2x the target or more, then scale down. 2560x1440 is made from 5120x2880.
3. Hide menus, buttons, headline and debug panels. Turn on anything the site shows
   half-finished: without the headline to explain it, grey or dark parts look like a fault.
4. Read the canvas inside the same frame it was drawn, or it comes out black. Find it by its
   engine mark: asking an unclaimed canvas for a 2D context stops the scene from starting.

## Rebuild in Blender
- Export the site's real models, with vertex colours, instead of modelling lookalikes.
  Geometry written in code can be run in Node and saved as plain numbers.
- Work on quick renders (under half size, few samples). Full size only for the last one or two.
- Use the site's own font. A variable font needs one weight fixed and its overlaps removed, or
  extruded letters show scars.
- Look at the last render at 1:1, piece by piece. Usual faults: things sunk into the ground or
  floating, glowing parts burnt to white, parts hidden inside others, a dull or cropped name.

## Layout
- Desktop wallpaper: clear space on the left for icons and at the bottom for the taskbar. No
  text unless asked.
- Share or status card: the star must read at thumbnail size; that beats true scale.
- Clips: send an MP4 with every GIF, since some viewers show only a GIF's first picture. Count
  the frames before encoding.

## Keep it repeatable
Commit the finished picture AND its source (scene script, models, font, the exact command).
Use paths relative to the script, then run it once from the repo before committing. Before a
public repo: look for private paths, names and photos. Check if the folder is git-ignored.
