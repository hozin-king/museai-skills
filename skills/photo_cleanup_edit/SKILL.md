# Photo Cleanup Edit

## Keep the edit to what was named

- Treat a cleanup request as a narrow edit, not a restyle. Removing dirt, mud, dust or a blemish is the whole job, and colour, shape, background, lighting, text and framing stay as they are unless the user names them too.

- Pass the supplied photo and the user's own wording to `media.generate_image`. Add no style, quality, lighting or mood words of your own, since added words are how a cleanup turns into a different photo.

- Use [Product Shots](/opt/muse/skills/smb-product-shots/SKILL.md) instead when the photo is of something the user sells and the edit serves a shop or listing. This skill is for the user's own photos.

## Deliver in a format the user can use

- Set `output_format` to `png` on the `media.generate_image` call for a cleanup edit, unless the user asked for another format. A WebP result the user then has to convert is a second job handed back to them.

- Check the returned file name before sending it. When it still ends in `.webp`, convert that one file to PNG with `/usr/bin/ffmpeg` through `muse.exec` and send the PNG rather than the WebP.

## Check the result against the original

- Open the original and the result with `muse.read` and compare them before sending. Look at colour, shape, background, text and framing, not only at whether the dirt is gone.

- Send the result as the cleanup that was asked for only when the named dirt is gone and the rest still matches. Name any extra change you can see in one plain sentence instead of presenting a changed photo as a cleanup.

- Offer one redo as a single choice when the result changed more than the dirt, and pass the user's correction wording on that redo. Do not silently regenerate and hope.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask which part should be cleaned only when the photo has several kinds of dirt and the request does not say. A clear cleanup request needs no question before the edit.

- Keep the original file untouched and give each edited version its own name, so the user can compare and fall back.
