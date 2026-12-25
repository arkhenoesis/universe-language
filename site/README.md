# The web page

| File | Is |
| --- | --- |
| `words.json` | what the page says about claims, questions, ways in, support and ranks. Written by hand, in plain words |
| `page.json`, `claims.json` | the data of the page. **Generated** together with the catalogue: `python3 tools/crowd.py catalogue`. Do not edit |

The page fetches the two generated files from the main branch by itself. So it needs no update when claims, questions, checks or ranks change. The check of the rules fails when they are out of date.

- A claim that is overturned leaves the page by itself, and so does a question that is answered.
- `links_out.contact` (a mail address or a link) and `links_out.give` (a link) are empty at the moment. The page shows them as soon as they are filled in.
- Links may use `{repo}` for the address of this repository.
- Promise nothing here that the programme cannot keep today.
- `example.parts` are the roles of the [default way of working](../practice/way.md). The second one stands in the middle of the drawing. A test fails when the two do not name the same roles.
