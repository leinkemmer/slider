"""
    A simple slide generation tool with a markdown like syntax. This program generates a .tex file that can be build using Latex beamer (requires the beamerthemeeinkemmer.sty).
"""

import re
import sys

class IStream:
    def __init__(self, file_name):
        with open(file_name, 'r') as fs:
            content = fs.read()
        self.lines = content.split('\n')
        self.index = 0

    def peek(self):
        return self.lines[self.index]

    def read(self):
        self.index += 1
        return self.lines[self.index-1]

    def eof(self):
        return self.index >= len(self.lines)

def indent(str):
    import textwrap
    return textwrap.indent(str, 4*' ')


r_bold = [ re.compile(r'(.*?)\*{2}(.+?)\*{2}(?!\*)(.*)',re.DOTALL),
           r'\1\\textbf{\2}\3' ]

def process(text,regex,repl):
    text_old = ''
    while text_old != text:
        text_old = text
        text = regex.sub(repl,text)
    return text

def format_text(text):
    for regex,repl in [r_bold]:
        text = process(text,regex,repl)
    return text


def parse_text(fs):
    print(indent('starting text'))
    return fs.read();

r_itemize = re.compile('^\*(?!\*)(.*)')

def parse_itemize(fs):
    print(indent('starting itemize'))
    str = '\\begin{itemize}\n'
    while not fs.eof():
        line = fs.peek()
        m = r_itemize.match(line)
        if m:
            fs.read()
            str += indent('\\item ' + m.group(1) + '\n')
        else:
            break

    return str + '\\end{itemize}\n'


r_listing = re.compile(r'^(\s\s\s\s|\t)(.*)')

def parse_listing(fs):
    print(indent('starting listing'))
    str = '\\footnotesize \\begin{lstlisting}\n'
    while not fs.eof():
        line = fs.peek()
        m = r_listing.match(line)
        if m:
            fs.read()
            str += m.group(2) + '\n'
        else:
            break

    return str + '\\end{lstlisting} \\normalsize\n'

r_image       = re.compile(r'^\!')
r_image_full  = re.compile(r'^\!\((.*)\)')
r_image_row   = re.compile(r'^\!\[h=(.*?)\]\((.*)\)')

image_full_template = '\\begin{{center}}\\includegraphics[width={0}\\textwidth]{{{1}}}\\end{{center}}\n'
image_row = '\\includegraphics[height={0}\\textheight]{{{1}}}'

def parse_image(fs):
    line = fs.read()
    str = ''
    m_f = r_image_full.match(line)
    m_g = r_image_row.match(line)
    if m_f:
        str += image_full_template.format('0.95', m_f.group(1))
    elif m_g:
        str += '\\begin{center} '
        fns = m_g.group(2).split(',')
        str_lst = []
        for fn,i in zip(fns,range(len(fns))):
            str_lst.append( image_row.format(m_g.group(1), fn.strip()) )
        str += '\\hspace{2cm} '.join(str_lst) + ' \\hspace{2cm} \\end{center}\n' # TODO: this formatting has to be improved
    else:
        print('WARNING image line could not be matched: ', line)

    return str



block_template = '\\np\n{}'

def parse_block(fs):
    print(indent('starting block'))
    str = '';
    while not fs.eof():
        line = fs.peek()
        # if empty line return from block
        if line.strip() == '':
            fs.read()
            break
        # bullet points
        elif r_itemize.match(line):
            str += parse_itemize(fs)
        # program listings (code)
        elif r_listing.match(line):
            str += parse_listing(fs)
        # image
        elif r_image.match(line):
            str += parse_image(fs)
        # regular text
        else: 
            # insert a linebreak if the last line was a regular text string as well
            if len(str) != 0 and not str.endswith('\n'):
                str += '\\linebreak \n' + parse_text(fs)
            else:
                str += parse_text(fs)

    if not str.endswith('\n'): str += '\n'
    return block_template.format(format_text(str))


frame_template = '\n\\begin{{frame}}[fragile]{{{0}}}\n{1}\n\\end{{frame}}\n'

def parse_slide(fs, title):
    print('Slide with title: ', title)
    str = ''
    while not fs.eof():
        line = fs.peek()
        # if new slide starts return from function
        if r_slide.match(line):
            break

        # if not empty we start a new block
        if line.strip() != '':
            str += parse_block(fs)
        else:
            fs.read()

    return frame_template.format(title, indent(str + '\\np'))

def replace_file_ext(fn, extension):
    from os.path import splitext
    return splitext(fn)[0]+'.' + extension

if len(sys.argv) != 2:
    print('ERROR: exactly one argument (the input file) is allowed')
    sys.exit(1)

fn_input  = sys.argv[1]
fn_output = replace_file_ext(fn_input, 'tex')

metadata = {'title':'Unspecified title', 'author':'', 'institution':'', 'workshop':''}

r_meta  = re.compile(r'^(title|author|institution|workshop)\s(.*)')
r_slide = re.compile('##\s*(.*)')

fs = IStream(fn_input)
with open(fn_output, 'w') as fs_out:
    # look for metadata at the beginning of the file
    while not fs.eof():
        line = fs.peek()
        m_meta  = r_meta.match(line)
        m_slide = r_slide.match(line)
        if m_meta:
            fs.read()
            if m_meta.group(1) in metadata.keys():
                metadata[m_meta.group(1)] = m_meta.group(2)
                print('added haeder entry: ', m_meta.group(1))
            else:
                print('WARNING unknown header key: ', m_meta.group(1))

        elif line.strip() == '':
            fs.read() # ignore empty lines
        elif m_slide:
            break
        else:
            print('WARNING ignoring non empty line in header: ', line)

    header = open('template.tex').read().format(metadata["title"], metadata["author"], metadata["institution"], metadata["workshop"])
    fs_out.write(header)

    # process the slides
    while not fs.eof():
        line = fs.peek()
        m_slide = r_slide.match(line)
        if m_slide:
            fs.read()
            fs_out.write( parse_slide(fs, m_slide.group(1)) )
        elif line.strip() != '':
            fs.read()
            print('WARNING ignoring non empty line: ', line)
        else: # empty string
            fs.read()

    fs_out.write('\n\\end{document}')

