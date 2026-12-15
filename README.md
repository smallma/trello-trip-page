# Trello Trip Page

**English** · [正體中文](README.zh-Hant.md) · [日本語](README.ja.md)

Turn a Trello travel board into **one phone-friendly HTML file**. Send it to your travel companions, save it for the train, or publish a link on Vercel.

![The same fictional harbor trip in English, Traditional Chinese and Japanese](docs/preview.png)

When the last ferry leaves at 16:40, that’s the detail you want on the screen before you open the day. Expand the route for the pier number, crossing time and a story about the lighthouse. The checklist at the end keeps track of what still needs a second look.

## Try it in a minute

Download **Code → Download ZIP**, unzip it and open a terminal in the folder. With Python 3.9+ installed, run the following command. The renderer uses only the standard library.

```sh
python3 scripts/render.py examples/en.json public/index.html
```

Open `public/index.html` in a browser. Try a day, expand a story and tick a task. The itinerary works offline. Opening external sources requires a connection. Progress is local to the browser when storage is available.

## Use your board

Open the folder in a coding assistant that can read files, or copy this repository as `trello-trip-page/` into your assistant’s skills directory. Give it a board link through an authorized Trello connector or supply a local JSON export.

> Follow SKILL.md to turn my Trello board into a mobile itinerary in English. Check closing days and last return services against operator sites. Keep alternative routes separate, flag anything unconfirmed, and save the result locally.

The assistant reads the board, checks sources with its web tools and writes a [reviewed itinerary JSON](docs/format.md). The Python script renders that file. You can also edit [the example](examples/en.json) by hand. The sample trip and its links are fictional.

## Share the itinerary

Keep board exports, names, ticket files and reservation codes in a private workspace. Review the generated page and every link before sharing. Send the HTML directly or follow the [Vercel publishing guide](docs/publish.md) to share a URL.

**Planning another trip?** Star the repository to find it again. If a board layout trips up the workflow, open an issue with a small fictional example.
