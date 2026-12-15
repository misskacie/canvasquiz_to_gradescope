# Canvas Quiz to PDF for Gradescope

In its current state this is not fully automated and requires manual
setup adjustment for the usecase. This is optimised specifically to export syntax highlighted code PDF's
and is not general purpose, but consists of relatively small amount of code so can serve as a starting point.

- Create folders `responses` and `generated`.

- Populate a `.env` file with a copied canvas session cookie string, obtained from
network tab of browser devtools for a request on canvas.

- Download the quiz analysis report csv for the quiz from the quiz statistics page, (this can be automated using the session cookie but isn't at the moment), which is used to link student id and canvas id.

- Run `download_canvas_response_html.py`. This downloads the headless html page from speedgrader. The csv file export contains the responses but have had the html stripped off, leaving no control over how this is done. Downloading the speedgrader html means the html of the response
can be parsed however desired.

- Run `pdfgen.py`. This creates a typst `.typ` file for each submission and compiles it into a pdf.
    - Currently this formats each question on its own page, except where otherwise specified by hardcoded rules, and it skips auto marked question numbers etc. This needs to be adjusted for specific use case.

- Copy one of the .typ files and turn it into a blank templtae by removing the responses and compiling it, for uploading to gradescope.

- On gradescope upload the template, and for each question put a box around it. The page length will scale with the length of the content so a response is guaranteed to always be on one page only. Gradescope only tracks the page number for the question selection boxes, so it does not matter that the page length does not match between template and real responses.

- Upload the generated pdfs.

## Examples
Example template files are attached, but are not used by the code.

## Author
Kacie Beckett