from concurrent.futures import ThreadPoolExecutor
from BookerDownloadTool.util import request_retry
from pyquery import PyQuery as pq
from EpubCrawler.img import process_img
from BookerMarkdownTool.tomd import tomd
import os
from os import path
import sys
import subprocess as subp

def get_tut_links():
    st = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    url = 'https://www.tutorialspoint.cn/'
    html = request_retry('GET', url).text
    rt = pq(html)
    links = []
    for i, el in enumerate(rt.find('.menu li a')):
        if i < st: continue
        el = pq(el)
        name = el.attr('href').split('/')[1]
        link = el.attr('href')
        link = 'https://www.tutorialspoint.cn' + link
        links.append([name, link])
    return links

def get_toc(link, name):
    html = request_retry('GET', link).text
    rt = pq(html)
    toc = []
    el_links = rt.find('.toc li.heading, .toc li a')
    l = len(str(len(el_links)))
    for i, el in enumerate(el_links):
        el = pq(el)
        no = str(i).zfill(l)
        sub_link = el.attr('href')
        if sub_link:
            # if not sub_link.startswith(f'/{name}/'):
            #     continue
            if sub_link.count('/') < 2: continue
            if sub_link.startswith('https://') or sub_link.startswith('http://'):
                continue
            name = no + '_' + sub_link.split('/')[2][:-4]
            toc.append([name, 'https://www.tutorialspoint.cn' + el.attr('href')])
        else:
            toc.append([no, el.text().strip()])
    if toc:
        toc[0][0] = 'README'
    return toc

def get_page_html(link):
    if not link.startswith('https://'):
        return f'<html><body><h1>{link}</h1></body></html>'
    else:
        html = request_retry('GET', link).text
        rt = pq(html)
        el_title = rt.find('#mainContent>h1').eq(0)
        title = el_title.text().strip()
        el_title.remove()
        content = rt.find('#mainContent').html()
        return f'<html><body><h1>{title}</h1>\n{content}</body></html>'

def tr_dl_tut(n, l, out_dir):
        print(n)
        pj_dir = path.join(out_dir, n)
        # if path.isdir(pj_dir):
        #     continue
        os.makedirs(pj_dir, exist_ok=True)
        img_dir = path.join(pj_dir, 'img')
        os.makedirs(img_dir, exist_ok=True)
        toc = get_toc(l, n)
        for n, ll in toc:
            print(ll)
            ofname = path.join(pj_dir, f'{n}.md')
            if path.isfile(ofname):
                continue
            html = get_page_html(ll)
            imgs = {}
            html = process_img(html, imgs, page_url='https://www.tutorialspoint.com')
            md = tomd(html)
            open(ofname, 'w', encoding='utf8').write(md)          
            for iname, img in imgs.items():
                iname = path.join(img_dir, iname)
                open(iname, 'wb').write(img)
        if not path.isfile(path.join(pj_dir, 'SUMMARY.md')):
            subp.run(['md-tool', 'summary', pj_dir], shell=True)

def main():
    out_dir = './docs'
    os.makedirs(out_dir, exist_ok=True)
    nthreads = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    links = get_tut_links()
    pool = ThreadPoolExecutor(nthreads)
    hdls = []
    for n, l in links:
        h = pool.submit(tr_dl_tut, n, l, out_dir)
        hdls.append(h)
        if len(hdls) > nthreads:
            for h in hdls: h.result()
            hdls = []
    for h in hdls: h.result()
    hdls = []

if __name__ == '__main__': main()