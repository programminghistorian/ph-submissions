---
title: Scraping Media Resources from Archived Web Pages on the Wayback Machine
slug: scraping-media-archived-web-wayback-machine
layout: lesson
collection: lessons
date: YYYY-MM-DD
authors:
- Richard Lewei Huang
- Yufeng Zhao
reviewers:
- Robert St John Smith
- Astrid Van den Bossche
editors:
- Massimiliano Carloni
review-ticket: https://github.com/programminghistorian/ph-submissions/issues/656
difficulty: 3
activity: 
topics: 
abstract: Short abstract of this lesson
avatar_alt: Visual description of lesson image
doi: XX.XXXXX/phen0000
---
{% include toc.html %}

## Introduction

In this lesson, you will learn how to scrape media resources from historical web pages preserved in the Internet Archive’s Wayback Machine.

As historians turn their attention to the 1990s and early 2000s, web archives are becoming increasingly valuable sources for historical research. While many web archives like the Wayback Machine let users view archived pages individually, researchers who want to perform computational or quantitative analysis may prefer to access archived web content programmatically to download archived web pages in bulk and extract specific page elements for further analysis.

In this lesson, you will learn how to access the Wayback Machine programmatically to scrape media resources from archived web pages. In the case study, you will build a small dataset of [banner advertisements](https://en.wikipedia.org/wiki/Web_banner) appearing on home pages of popular Japanese-language websites in the month of May 2000. Such a dataset can be used to study the evolution of web design and advertising practices on the Japanese-language web in the early 2000s. The techniques introduced in this lesson are generally similar to standard web scraping techniques, but we will cover a number of challenges specific to scraping historical web pages archived on the Wayback Machine.

### Prerequisites

This lesson is intended for readers with an intermediate-level understanding of Python and web development. To follow along, you will need familiarity with basic web scraping techniques using Python and BeautifulSoup, and some experience working with web APIs. If you are new to Python and HTML, you can consult Programming Historian lessons on [Python](https://programminghistorian.org/en/lessons/introduction-and-installation) and [HTML](https://programminghistorian.org/en/lessons/viewing-html-files), and subsequent lessons in that series. The online textbook [Introduction to Cultural Analytics and Python](https://melaniewalsh.github.io/Intro-Cultural-Analytics/welcome.html) also offers an excellent [chapter on web scraping](https://melaniewalsh.github.io/Intro-Cultural-Analytics/04-Data-Collection/00-Data-Collection.html) for beginners.

Although some prior experience with the Wayback Machine would be helpful, the following section provides the background information necessary for this lesson. In particular, we recommend that all readers, regardless of experience, read the subsection titled "Recomposition of Archived Web Pages and Temporal Coherence" in the next section, as it covers some technical details about how the Wayback Machine serves archived web content that are important for understanding the scraping techniques introduced in this lesson.

While the case study involves scraping Japanese-language web content, knowledge of Japanese is not required. The techniques introduced in this lesson can be adapted for content in other languages.

#### Technical Prerequisites

This lesson is designed to be followed using a Jupyter notebook. You can also use another Python environment of your choice, although the instructions in this lesson assume that you are working in a notebook and may need to be adapted accordingly. If you are using Jupyter, each Python code snippet in the case study part of the lesson should be run in a separate cell, and you must run the code snippets in the order in which they appear in the lesson. If you are not familiar with Jupyter notebooks, you can consult the Programming Historian lesson [Introduction to Jupyter Notebooks](https://programminghistorian.org/en/lessons/jupyter-notebooks). 

You can follow the lesson on any mainstream operating system. You will need to have the following Python libraries installed:

- [Requests](https://requests.readthedocs.io/en/latest/)
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/)
- [Tenacity](https://tenacity.readthedocs.io/en/latest/)

The lesson was created and tested on Python 3.10, with Requests 2.32.5, BeautifulSoup 4.11.1, and Tenacity 8.2.3. 

##### A Note about Internet Connection Speed and Code Runtime

You will need a reliable internet connection for scraping. Depending on your internet connection speed, the scraping process in this lesson may take 15-25 minutes or longer to complete. 

If you encounter connection issues during scraping, you should first check if the Wayback Machine itself is accessible to you by visiting [web.archive.org](https://web.archive.org). If the Wayback Machine itself is experiencing downtime, you should wait until it is back online before attempting the lesson. You can check the [Wayback Machine's Mastodon account](https://mastodon.archive.org/@internetarchive) for official announcements and [Downdetector](https://downdetector.com/status/internetarchive/) for user reports about the Wayback Machine's status.

If the Wayback Machine is accessible to you but you are still having trouble running the code, you can try restarting your Jupyter notebook’s Python kernel to resolve potential issues with your Python session. If you are experiencing network connectivity issues, such as repeated connection timeouts, you can try switching to a different internet connection or using a service like [Cloudflare Warp](https://1.1.1.1/) or another commercial VPN service. 

### Ethical and Legal Considerations when Using Archived Web Data

Before we dive into the technical aspects of web scraping, it is important to consider ethical and legal implications of using web archives for research purposes. Much of the content archived on the Wayback Machine was created by users who might not have anticipated that it would be preserved and analyzed decades later. Some archived web content may have been created by children or members of other vulnerable or marginalized groups and may contain sensitive personal information. Scraping and reusing such content may cause unintentional harm to individuals whose data is being processed.[^1] It is important to keep these questions of privacy and consent in mind when deciding what content to scrape and how to use it in your research. In the case study, you will scrape banner ads appearing on the homepages of the most visited websites in Japan. The privacy risks associated with collecting these commercial materials designed for public display should be relatively low. 

It is also worth keeping in mind that archived web content was produced within specific cultural and historical contexts that may be difficult to recover if individual elements of the page are taken out of context and placed in a database. When designing your own projects, you should remain mindful of the context in which historical content was created, and strive to minimize potential harms. 

Copyright of archived web materials usually belongs to their original authors or other rights holders. In many jurisdictions, limited use of copyrighted materials is permitted for research and educational purposes under copyright exceptions such as fair use or fair dealing provisions.[^2] You should always check the relevant copyright laws before reusing or publishing archived material. 

Lastly, large-scale scraping can strain the technical infrastructure of web archives. In this lesson, we will demonstrate how to reduce the potential impact of scraping by implementing delays between requests and reusing connections through a `Session` object in the Requests library (as explained later in this lesson). When designing your own scraping projects, you should always strive to minimize your traffic footprint on the archive’s servers and respect any restrictions on automated access.

### Learning Outcomes

By the end of this lesson, you will be able to: 

- Programmatically check the availability of archived snapshots of web content on the Wayback Machine using the CDX Server API.
- Download archived web page snapshots in bulk. 
- Identify and download specific media resources embedded in those archived web pages.
- Understand the Wayback Machine’s recomposition process and evaluate the temporal coherence of media resources embedded in archived web pages. 
- Understand the technical limitations and ethical considerations associated with scraping the Wayback Machine and using archived web content for historical research.

## Web Archiving Basics

Founded in 1996, the Internet Archive’s Wayback Machine is one of the world’s first web archives. It became publicly accessible in 2001 at [web.archive.org](http://web.archive.org), and by October 2025, it held over one trillion archived web pages from around the world.[^3] The Wayback Machine proactively archives the web by running web crawlers, which are programs that systematically browse and download content from the web for preservation. The Wayback Machine archives many types of web content: not only web pages, but also images, PDFs, audio/video files, and so on. 

In the rest of the lesson, we will use the term **resource** to refer to any type of web content identified by a uniform resource locator (URL). We use the verb **capture** to refer to the act of saving a resource for inclusion in a web archive, and a resource that is captured at a particular point in time is referred to as an **archived snapshot** of the original web resource.[^4]

### Tools for Accessing Web Archives: APIs and Research Toolkits

There are different ways to access the Wayback Machine programmatically. In this lesson, you will use the Wayback Machine's [CDX Server API](https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server) in a first step to identify available archived snapshots before downloading them. CDX stands for Capture Index, the metadata format used by the Wayback Machine to index archived web resources.[^5] The CDX Server API provides, in a tabular, machine-readable format, information that is accessible through the Wayback Machine’s web interface. The Wayback Machine can also be queried through the [Wayback Availability JSON API](https://archive.org/help/wayback_api.php) and the [Memento Protocol API](https://ws-dl.blogspot.com/2013/07/2013-07-15-wayback-machine-upgrades.html), though the CDX Server API offers more types of information and greater filtering capabilities than the other two APIs. 

For large-scale projects involving hundreds or thousands of URLs, you may want to consider using the Internet Archive’s [Archives Research Compute Hub](https://archive-it.org/arch/), which allows you to perform full-text search and data visualization tasks directly on some of the web archive datasets hosted by the Internet Archive. However, researchers need to apply to the Internet Archive for access to this service. 

#### A Note about Web Scraping Libraries

In this lesson, once you have identified the available archived snapshots you want to download using CDX Server API, you are going to use the [Requests](https://requests.readthedocs.io/en/latest/) library to download archived web content from the Wayback Machine. 

The Requests library is a simple and effective tool for making HTTP requests in Python, and it is suitable for the goals of this lesson, but it has many limitations when it comes to processing complex web pages (some of these limitations will be discussed later on). If you are interested in scraping complex web pages, you may want to consider using more powerful tools like [Playwright](https://playwright.dev/) and [Selenium](https://www.selenium.dev/), which can control a web browser to render and scrape content from complex web pages. Both tools can be used with Python. However, these tools may also require more advanced programming skills and technical knowledge to set up and use effectively.

### Recomposition of Archived Web Pages and Temporal Coherence

Web archive scholars have long emphasized that the web page snapshots displayed on the Wayback Machine are not necessarily identical to how pages originally appeared due to technical complexities in capturing and rendering web content.[^6] While a full discussion of these complexities is beyond the scope of this lesson, it is important to understand that an archived web page and the media elements embedded in it may have been captured at different times.

A web page consists of an HTML file and embedded resources, such as images, scripts, or stylesheets, which are referenced in the HTML by their URLs. However, when capturing a web page for preservation, due to technical and network constraints, the Wayback Machine’s crawler cannot always capture all resources embedded in a web page at the same time as the page itself. Therefore, when a user requests an archived web page snapshot, the Wayback Machine delivers a "best effort" reconstruction of a web page by rewriting URLs in the archived HTML file so that each embedded resource loads from its available archived snapshot that is closest in time to the timestamp of the main HTML file. This process is known in web archive scholarship as **recomposition**.[^7] Sometimes, the Wayback Machine may retrieve archived snapshots of embedded page resources that were captured months or even years before or after the capture date of the web page itself, creating temporal inconsistencies that may complicate historical interpretation. 

In this lesson, you will learn how to evaluate whether an embedded resource is **temporally coherent** with the recomposed web page snapshot displaying it. In other words, you will evaluate whether a user visiting the original web page at the time of its capture would likely have encountered the same version of the embedded resource that now appears in the Wayback Machine’s recomposed page snapshot. 

### A Guided Example: The Archived Google Homepage

To better understand how the Wayback Machine serves archived web content, let us look at a real-life example: an archived snapshot of Google's home page, available at [https://web.archive.org/web/20000301105534/http://www.google.com/](https://web.archive.org/web/20000301105534/http://www.google.com/).

#### Anatomy of the URL of an Archived Snapshot

The URL of an archived snapshot of a web resource on the Wayback Machine follows this format:

```
https://web.archive.org/web/[timestamp][optional rewrite modifier]/[original URL]
```

- **Timestamp**: The exact point in time the archived web resource was captured, formatted in `yyyymmddhhmmss`. On the Wayback Machine, the timestamp is recorded in Coordinated Universal Time (UTC).
- **Rewrite modifier**: Controls how content is served from the Wayback Machine's server to the user. This example URL does not contain a rewrite modifier, but we will explain its role shortly.
- **Original URL**: The original URL of the archived web resource.

Therefore, the example URL tells the Wayback Machine to return an archived snapshot of **http://www.google.com** captured on **March 1, 2000, at 10:55:34 UTC**. 

#### URL Rewriting and Redirection

Load the example URL in your browser and use the inspector tool to examine the Google logo (on Chrome and Firefox, this can be done by right clicking the Google logo and clicking Inspect). You should see the following HTML code: 

```html
<img src="/web/20000301105534im_/http://google.com/images/Title_HomPg2.gif" width="600" height="130" border="0" usemap="#map1" alt="Google">
```

Here you can see how the Wayback Machine has rewritten the `src` attribute (which specifies the source URL of the image) of this `<img>` tag in the original HTML to tell the browser to request an archived copy of `Title_HomPg2.gif` corresponding to **the same timestamp** as the archived web page. But what if no copy of `Title_HomPg2.gif` was captured at that exact point in time?

In that case, the Wayback Machine quietly redirects the request to the **closest available archived version** of that image file. You can observe this redirection by right-clicking on the Google logo and opening the image in a new browser tab. You will see the URL of the selected archived image snapshot in your browser’s address bar: 

```
https://web.archive.org/web/20000407103739im_/http://google.com/images/Title_HomPg2.gif
```

As this URL indicates, the Google logo image was actually captured on April 7, 2000, which is more than a month after the web page snapshot itself was captured. 

#### Evaluating Temporal Coherence Through Analyzing HTTP Response Headers

However, despite the difference in capture dates, this Google logo image captured on April 7, 2000 might have been the same logo that a user would have seen when accessing google.com on March 1, 2000. Is there a way to evaluate whether an archived media resource appearing in a web page snapshot captured at a given date really matches what users would have seen on the page that day?

Web archive scholars Scott G. Ainsworth, Michael L. Nelson, and Herbert Van de Sompel proposed a method to determine whether an archived embedded resource is *temporally coherent* with the web page it appears on by examining the [`Last-Modified` HTTP response header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Last-Modified) of archived resources.[^7] 

An [HTTP response header](https://developer.mozilla.org/en-US/docs/Glossary/Response_header) is a piece of metadata that a web server sends to a client (such as a browser, a crawler, or a scraping script) alongside a web resource, and it can provide contextual information about the resource being served. The `Last-Modified` header indicates the date and time at which a particular resource was last modified on the server. 

The Wayback Machine logs the `Last-Modified` header it receives when capturing resources from the live web, and it [includes the original](https://ws-dl.blogspot.com/2015/08/2015-08-28-original-header-replay.html) `Last-Modified` header under the name `x-archive-orig-last-modified` in the HTTP response headers of archived snapshots. 

While HTTP headers are normally not visible to users, you can use the command-line tool [curl](https://en.wikipedia.org/wiki/Curl) to get the value of the `x-archive-orig-last-modified` header of the redirected image snapshot. Linux and macOS users can run the following command in their terminal:  

```shell
curl -ksI "https://web.archive.org/web/20000407103739im_/http://google.com/images/Title_HomPg2.gif" | grep -i "x-archive-orig-last-modified"
```

Windows users can run the following command in their PowerShell: 

```powershell
curl.exe -ksI "https://web.archive.org/web/20000407103739im_/http://google.com/images/Title_HomPg2.gif" | Select-String -Pattern "x-archive-orig-last-modified"
```

The returned value should be a timestamp in the [HTTP Date header format](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Date):
```
x-archive-orig-last-modified: Tue, 29 Feb 2000 08:46:01 GMT
```

This header suggests that the image captured on April 7, 2000 was last modified on Google's server on February 29, 2000. Therefore, a user visiting Google on March 1, 2000 would likely have seen the same image as the one captured on April 7, 2000, since the image was last modified before the capture of the web page. Thus, the image is *prima facie* (on the basis of the available evidence) temporally coherent with the snapshot. 

In addition to the `x-archive-orig-last-modified` header, the Wayback Machine provides a special header named `memento-datetime`, which indicates the capture date and time of the snapshot it is serving. You can use `curl` again to retrieve the `memento-datetime` header of the Google logo snapshot. Linux and macOS users can run: 

```shell
curl -ksI "https://web.archive.org/web/20000407103739im_/http://google.com/images/Title_HomPg2.gif" | grep -i "memento-datetime"
```

Windows users can run: 

```powershell
curl.exe -ksI "https://web.archive.org/web/20000407103739im_/http://google.com/images/Title_HomPg2.gif" | Select-String -Pattern "memento-datetime"
```

You should see the following output: 

```
memento-datetime: Fri, 07 Apr 2000 10:37:39 GMT
```

The result matches the timestamp (`20000407103739`) in the URL of the archived image snapshot. In the following sections, you will learn how to access these headers in Python to evaluate temporal coherence. 

#### Rewrite Modifiers

Return to the Google logo URL again:

```
https://web.archive.org/web/20000407103739im_/http://google.com/images/Title_HomPg2.gif
```

The part between the timestamp and the original URL (which is `im_` in this example) is called a **rewrite modifier**.[^8] It tells the Wayback Machine how to serve the archived content. The `im_` modifier instructs the Wayback Machine to return an image file to be displayed on a web page snapshot. To see the effect of this modifier, try [accessing the snapshot of the Google logo without the modifier](https://web.archive.org/web/20000407103739/http://google.com/images/Title_HomPg2.gif) in your browser. The Wayback Machine will return the image alongside a toolbar that allows you to navigate between different snapshots of the same URL. 

Usually, rewrite modifiers are added by the Wayback Machine when rewriting URLs during recomposition. When scraping the Wayback Machine, you can also use these modifiers to control how it returns archived web content. 

In the case study, you will use the `id_` modifier to get the raw HTML of archived web pages, with the original URLs preserved, so that you can identify the URLs of embedded images of interest. You will use the `im_` modifier to download archived snapshots of those images. 

A list of common rewrite modifiers is provided below for your reference[^9]: 

| Rewrite modifier            | Meaning                        |
| --------------- | ------------------------------- |
| `im_`, `oe_`    | Return most image, audio, and video files for display inside a web page. `oe_` is usually used for legacy embedded media formats like Flash and VRML.      |
| `id_`           | Return an archived HTML, CSS, or JavaScript file as-is, without rewriting internal URLs.     |
| `cs_`, `js_`    | Return a CSS or JavaScript file with internal URLs rewritten.   |
| `if_`, `fw_`    | Used originally by the Wayback Machine for displaying HTML content in `<iframe>` and `<frame>` elements. You can also manually apply either of them to retrieve a recomposed archived web page without displaying the Wayback Machine toolbar. |

## Case Study: Building a Dataset of Historical Banner Ads Appearing on Popular Japanese Websites

In the rest of this lesson, you will build a dataset of banner ads appearing on popular Japanese-language websites in May 2000 by scraping the Wayback Machine.

Banner ads are an early form of web advertising. Widely considered a visual and privacy nuisance, banner ads nevertheless played an important role in shaping the visual landscape of the early commercial web.[^10] A dataset of banner ads can be useful for researchers interested in the history of online advertising, the visual culture of the early web, and the study of web archiving itself. 

In 2023, the authors of this lesson published a banner ad dataset containing 22,915 historical banner ads scraped from archived snapshots of more than 77,000 historical URLs.[^11] The dataset can be browsed on [Banner Depot 2000](https://banner-depot-2000.net), a website where visitors can search for banners by keyword, and compose found poetry using individual frames of banner ad images.

In this lesson, you will build a smaller version of that dataset focusing on Japanese-language banner ads. You will accomplish this by following these steps:
 - Defining a list of URLs of web pages from which to scrape banner ads.
 - Identifying available archived snapshots of these URLs using the CDX Server API.
 - Downloading the relevant archived web page snapshots from the Wayback Machine.
 - Detecting potential banner ads in the downloaded web page snapshots and extracting their image URLs.
 - Downloading archived snapshots of the images at those URLs from the Wayback Machine.
 - Evaluating the temporal coherence of the downloaded banner ad images.
 - Consolidating and exploring the dataset.  

To follow the lesson, download the lesson files available [here](http://example.com/placeholder), and unzip the downloaded file into a new directory.  You can either create a new Jupyter notebook in that directory or use the notebook provided in the lesson files, named `lesson-notebook.ipynb`, which contains all the Python code snippets in the lesson. If you create your own notebook, add each code snippet to a separate cell. In either case, run the code cells in the order in which they appear. 

### Defining a List of URLs

A first step is to identify the websites you want to focus on and prepare a CSV file containing their URLs. For this case study, a list of the top-50 most visited websites by home internet users in Japan in May 2000 was used to identify which websites to focus on. The list was originally published by the Japanese media company Nikkei BP. It is cited and preserved in the appendix of a [2000 study of e-commerce websites in the United States and Japan](https://firstmonday.org/ojs/index.php/fm/article/view/802) by Internet researcher Kumiko Aoki, published in the open-access internet research journal _First Monday_.[^12] 

For this lesson, you will download the last archived snapshot of each website’s home page captured in May 2000 and extract banner ads from them. A CSV file containing the list of websites has already been prepared and is provided in the lesson files under the name `nikkeibp-may2000-abridged.csv`.

When preparing the CSV file, we removed four websites from the original list because they do not feature mainly Japanese-language content: microsoft.com (ranked #2), msn.com (ranked #9), real.com (ranked #44), and geocities.com (ranked #46). Following the original study and through manual examination of archived snapshots, we also removed the websites nifty.ne.jp (ranked #6) and infoweb.ne.jp (ranked #11), because both redirected to nifty.com (ranked #5) in May 2000. This leaves 44 websites to scrape.

The CSV file is formatted as follows, with one column (`rank`) containing the website rankings and another (`url`) containing the list of URLs:

| rank | url             |
| ---- | --------------- |
| 1    | yahoo.co.jp     |
| 3    | biglobe.ne.jp   |
| 4    | geocities.co.jp |
| ...  | ...             |

If you are adapting this workflow for your own research, you can prepare a CSV file containing your own selection of URLs. The only column required by the code is `url`; the `rank` column contains contextual information specific to this case study.

### Identifying Available Archived Snapshots
#### Using the Wayback Machine CDX Server API

Now that you have a list of URLs you want to investigate, the next step is to query the CDX Server API to identify available archived snapshots and retrieve their metadata. You will then use this metadata to download the corresponding archived web pages from the Wayback Machine. 

The base URL to access the CDX Server API is:

```
https://web.archive.org/cdx/search/cdx?url=[original URL of a web resource]
```

By default, the API returns a list of all snapshots of the given URL along with their metadata, but you can use query parameters to format and filter the results. A full list of available parameters can be found on the API [documentation page](https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server) in the GitHub repository of the `wayback` project, which is the underlying software powering the Wayback Machine.

As an example, let's first use the API to fetch a list of snapshots of google.com. The Wayback Machine has more than 18 million [archived snapshots](https://web.archive.org/web/20010101000000*/google.com) of google.com at the time of writing. You can add the parameters `from`, `to`, `filter`, and `limit` to make the API return only the last five snapshots captured between May 1 and May 31, 2000 with the HTTP response status code `200` (the meanings of HTTP response status codes will be discussed later):

```
https://web.archive.org/cdx/search/cdx?url=google.com&from=20000501000000&to=20000531235959&filter=statuscode:200&limit=-5
```

You can copy and paste the URL above into your browser to view the results of this request. The returned data is in a tabular format with the columns separated by spaces. Each line represents an archived snapshot of the URL. The first line looks like this:

```csv
com,google)/ 20000511233532 http://www.google.com:80/ text/html 200 GEXLB6VHTSJANXBP6HPHSZIZAK3KJZCU 1810
```

The default column order is:

```csv
"urlkey","timestamp","original","mimetype","statuscode","digest","length"
```

A detailed explanation of the meanings of the columns is available in the [documentation](https://support.archive-it.org/hc/en-us/articles/115001790023-Access-Archive-It-s-Wayback-index-with-the-CDX-C-API) of the Internet Archive's Archive-It service.[^13] The key columns you will use in this lesson are `timestamp` and `statuscode`.

The `timestamp` identifies the exact point in time a web resource was captured. It is the same timestamp you would see in a Wayback Machine URL. The example line therefore represents a snapshot of [http://google.com](http://www.google.com), captured on May 11, 2000, at 23:35:32 UTC. 

The `statuscode` represents the [HTTP response status code](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status) received by the Wayback Machine's crawler from a web server when the crawler attempts to capture a resource from that server. 

HTTP response status codes are three-digit numbers sent by a web server to a client indicating the result of an HTTP request. The status code in the returned CDX data can reveal whether a resource was successfully captured by the crawler (usually indicated by a `200` status code, as in the example above). A `3XX` status code indicates a redirect, and a `4XX`/`5XX` status code generally indicates an unsuccessful request.

These status codes, recorded at the time of capture, should be distinguished from the **status codes returned by the CDX Server API** and the **status codes returned by the Wayback Machine’s server**. You will use the status codes returned by the CDX Server API to determine whether an API query is successful. When scraping archived web content, you will use the status codes returned by the Wayback Machine’s server in conjunction with the HTTP response headers to determine whether the Wayback Machine has an archived snapshot of a web resource available for download; whether a URL is excluded from the Wayback Machine; and whether your scraping request is being temporarily blocked by the Wayback Machine. These status codes will be covered in the relevant sections. 

#### Managing Requests and Rate Limits

The Wayback Machine employs rate limiting to prevent server overload from excessive requests. When you exceed rate limits, the Wayback Machine typically returns an HTTP `429` (Too Many Requests) status code. This applies both to requests to the CDX Server API and to requests for archived web resources.[^14]

To reduce the load on the Wayback Machine’s servers and avoid exceeding rate limits, you will add a delay between each request when scraping the Wayback Machine. However, if you still hit rate limits, you can use the Tenacity library to build a [decorator](https://docs.python.org/3/glossary.html#term-decorator) that helps you automatically retry failed requests.A decorator allows you to extend or modify the behavior of a function without changing the code within the function itself.

Below you will define a reusable decorator named `retry`, which you will later apply to functions that make requests to the Wayback Machine. Add the following code to the first cell of your Jupyter notebook:

```python
import tenacity

retry = tenacity.retry(
    stop=tenacity.stop_after_attempt(12), 
    wait=tenacity.wait_exponential(multiplier=1, min=2, max=64)
)
```

You can apply the decorator by adding `@retry` immediately above any function definition. The decorator automatically reruns the decorated function if the function raises an exception, with exponentially increasing wait times between attempts (starting at 2 seconds and increasing up to a maximum of 64 seconds). If the function has not executed successfully after twelve attempts, the decorator stops retrying and raises an exception.[^15]

#### Querying the CDX Server API for Multiple URLS

Now that you have set up a mechanism for retrying failed requests, you are ready to query the CDX Server API to retrieve metadata for each URL in your prepared list. First, load the URLs from the CSV file into a list named `urls_data`: 

```python
import csv
from pathlib import Path

csv_file = "nikkeibp-may2000-abridged.csv"

urls_data = []

with open(csv_file, mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    urls_data = list(reader)
```

Next, you will define a function to query the CDX Server API to retrieve information about available snapshots for each URL. For the purposes of this lesson, you will only retrieve metadata for the last snapshot of each website’s home page captured between May 1, 2000 and May 31, 2000 with an HTTP status code `200` in its CDX data, which indicates a successful HTTP response at the time of capture. The code below defines a function named `download_cdx_data` that retrieves this information for a given URL (`original_url`): 

```python
import time
import requests

@retry
def download_cdx_data(session, original_url): 
    base = "https://web.archive.org/cdx/search/cdx"
    params = {
        "url": original_url,
        "from": 20000501000000,
        "to": 20000531235959,
        "filter": "statuscode:200",
        "limit": "-1"
    }
    response = session.get(base, params=params)
    time.sleep(2)
    print(f"Queried CDX Server API for {original_url}; received status code {response.status_code}")
    if response.status_code == 403:
        print(f"Received 403 for {original_url}. This URL may be excluded from the Wayback Machine. Returning empty response.")
        return ""
    response.raise_for_status()
    return response.text
```

Since you will be making multiple requests to the same host, you can use a `requests.Session()` object, which improves network efficiency by reusing the underlying TCP connection for subsequent requests.[^16] The API parameters are stored in `params`. As discussed earlier, a delay between requests can help reduce the load on the Wayback Machine’s servers and avoid exceeding rate limits. Here, a manual two-second delay is introduced using `time.sleep(2)`. 

The CDX Server API returns an empty response with a `200` status code if the API query is successful but the Wayback Machine does not have any archived snapshots of the requested URL that match the specified filtering parameters. The API will return a `403` status code if a URL is excluded from the Wayback Machine (usually at the site owner's request). While you should not encounter any such URLs in this lesson, the `download_cdx_data` function is designed to handle these cases by returning an empty response for `403` status codes, rather than attempting further requests. 

The CDX Server API returns a `429` status code to rate-limit a client making excessive requests, and a `503` status code if the server is temporarily unavailable. In these cases, we want to raise an exception so that the `@retry` decorator can retry the request. However, by default, the Requests library does not raise an exception if it encounters an `4XX` or `5XX` HTTP status code. To ensure that the function raises an exception for unsuccessful requests, the `raise_for_status()` method is used on the response object. This method makes Requests raise an exception for HTTP `4XX` and `5XX` status codes (`HTTP 403` is handled separately in the function). The exception can then be handled by the `@retry` decorator. 

Now that you have defined the `download_cdx_data` function, you can apply it to each URL in your list. The code below loops through all URLs in `urls_data` to query the CDX Server API, and saves the results to `data/urls/[website URL]/cdx.csv`. By creating a separate directory for each URL, you can easily adjust the code to save additional snapshots for each URL in the future if needed. The code also checks for and skips any files already downloaded, so you do not have to restart from the beginning if the process is interrupted. This process should take about 10-15 minutes to finish, depending on your computer’s internet connection. 

```python
session = requests.Session()

for url in urls_data: 
    cdx_file_path = Path(f"data/urls/{url['url']}/cdx.csv")
    if cdx_file_path.exists():
        print(f"CDX data for {url['url']} already exists at {cdx_file_path}. Skipping.")
        continue

    cdx_data = download_cdx_data(session, url['url'])
    cdx_file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(cdx_file_path, 'w', encoding='utf-8') as cdx_file:
        cdx_file.write(cdx_data)
    print(f"CDX data saved for {url['url']} at {cdx_file_path}")

session.close()
```

You should now see a new directory named `data` created in your working directory (the directory containing your Jupyter notebook). The directory structure of `data/` looks like this:

```bash
- data/
  - urls/
    - 3web.ne.jp/
      - cdx.csv
    - asahi-net.or.jp/
      - cdx.csv
    - ...
```

Each CSV file contains the CDX Server API response for a particular URL. Some CSV files might be empty because the Wayback Machine does not have any archived snapshots of the URL that match the specified query parameters, or because access to the URL is restricted. In total, you should have 44 `cdx.csv` files. You will use the metadata stored in these files in the next section to identify and download the corresponding archived web pages from the Wayback Machine.

### Downloading Archived Web Pages from the Wayback Machine

#### Building a Download Function

While archived web resources can be downloaded using a simple HTTP request, in this lesson you will build a reusable download function to retrieve and process both web page snapshots and embedded media resources. Since both images and web pages can be accessed on the Wayback Machine using the same URL pattern, the same function can be designed to handle both resource types. You will use this function here to download web page snapshots and, again later in the lesson, to download banner ad images.

In addition to downloading a snapshot, the function should also do the following:
 - Return HTTP response headers. As mentioned earlier, this will help you determine whether a banner ad image is temporally coherent with the web page snapshot containing it. Additionally, you will use the [HTTP header `Content-Type`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Type) to detect the file type of the downloaded content. 
 - Handle legacy character encoding. [Character encoding](https://en.wikipedia.org/wiki/Character_encoding) refers to how textual data is represented on computers. Early non-English web pages often used region-specific encodings that have since been superseded by [UTF-8](https://en.wikipedia.org/wiki/UTF-8), a universal encoding standard. When working with such pages, you may need to detect or specify the correct encoding to read text properly.
 - Handle download errors appropriately. The function needs to be able to raise an exception if the download fails, to trigger a retry by the `@retry` decorator. This is a bit tricky, because unlike the CDX Server API, you cannot use HTTP status codes as the sole indicator for download success or failure when scraping archived snapshots from the Wayback Machine. The Wayback Machine currently returns [the same HTTP status code](https://github.com/edgi-govdata-archiving/wayback/issues/158) that its crawler encountered when capturing the original resource; at the same time, the Wayback Machine also returns a `404` status code for URLs with no archived snapshots available, a `403` status code for URLs excluded from the Wayback Machine, and a `429` status code for requests that are temporarily blocked by the Wayback Machine due to rate limits. The function therefore needs to distinguish between status codes originating from the archived resource and those indicating a problem with retrieving the snapshot from the Wayback Machine. In other words, it should raise an exception for erroneous status codes like `429` and `503` (indicating Wayback Machine server errors or rate limits) returned by the Wayback Machine, to trigger a retry by the `@retry` decorator. Erroneous status codes originating from the archived resource and `403`/`404` codes returned due to lack of archived snapshots or URL exclusion on the Wayback Machine should be handled gracefully without triggering retry.

Run the following code to define the `download_archived_snapshot` function: 

```python
@retry
def download_archived_snapshot(session, original_url, timestamp, rewrite_modifier="id_", sleep=1, use_apparent_encoding=True):
    snapshot_url = f"https://web.archive.org/web/{timestamp}{rewrite_modifier}/{original_url}"
    print(f"Fetching archived snapshot for: {snapshot_url}")
    response = session.get(snapshot_url, stream=True) 
    print(f"Received response with status code: {response.status_code}")
    time.sleep(sleep)

    if "memento-datetime" in response.headers: 
        # the presence of the header indicates archived snapshot retrieval successful
        # we don't care about the status code in this case
        content_type = response.headers.get("Content-Type")
        if content_type and content_type.startswith("text"):
            if use_apparent_encoding:
                response.encoding = response.apparent_encoding
            return {
                "status_code": response.status_code,
                "payload": response.text,
                "headers": dict(response.headers)
            }
        else:
            return {
                "status_code": response.status_code,
                "payload": response.content,
                "headers": dict(response.headers)
            }
    else: 
        # missing `memento-datetime` header indicates archived snapshot retrieval unsuccessful
        # we check the status code to determine the reason for failure
        if response.status_code in [403, 404]:
            print(f"Received {response.status_code} for {snapshot_url}. This URL may be excluded from the Wayback Machine or have no archived snapshot available. Returning status code and headers only.")
            return {
                "status_code": response.status_code,
                "payload": None,
                "headers": dict(response.headers)
            }
        else:
            # for other status codes (like 429), raise an exception to trigger retry
            response.raise_for_status()
```

This function downloads an archived snapshot of the `original_url` at the specified `timestamp`. By default, the Requests library follows redirects, which allows the Wayback Machine to redirect your request to the snapshot of the `original_url` that is closest to the specified `timestamp`. This replicates the URL redirection behavior on the Wayback Machine. Note that we set `stream=True` to avoid a bug that may be encountered when downloading a specific ad in this case study. This is not strictly necessary for downloading snapshots in general, and you can experiment with removing this parameter to see if the code still works for your own scraping project.

The default rewrite modifier `id_` returns an archived HTML file as-is, without rewriting links. The function also adds a default one-second delay between requests to avoid exceeding the rate limits. 

Upon receiving the response, the function first checks for the presence of the `memento-datetime` header to determine whether the response corresponds to an archived snapshot of the URL. If the header is present, it means that an archived snapshot of the web resource has been detected, regardless of the HTTP status code, and the function can return the content, status code, and headers of the response. 

If the content is text-based (e.g. an HTML document), the function by default will attempt to [automatically detect its encoding](https://requests.readthedocs.io/en/latest/api/#requests.Response.apparent_encoding) using the Requests library's built-in property `apparent_encoding`. This usually solves encoding issues when processing non-English web pages, but the auto-detection result might not always be correct, and you may need to experiment with different encoding detection mechanisms in your own scraping project. 

The status code in this case comes from the archived snapshot itself, and can be used to evaluate the downloaded content. For example, if an image is downloaded with a status code `404` and with `memento-datetime` header present, it means that the original server reported the file missing at capture time, and likely returned a placeholder image or an error page.

If the `memento-datetime` header is not present, the function checks the HTTP status code returned by the Wayback Machine. A `403` status code may indicate that the URL is excluded from the Wayback Machine, while a `404` status code may indicate that no archived snapshot of the URL is available. For these cases, the function returns the status code and the headers only. For other status codes (like `429`), the function raises an exception to trigger a retry.

#### Downloading Web Page Snapshots

You can now use the `download_archived_snapshot` function to download the web page snapshots identified previously through the CDX Server API and save them to `data/urls/[url]/[timestamp].html`. Since you only requested metadata for one snapshot for each URL when querying the API, you can just take the first line of the returned CDX data to get the timestamp of the snapshot to download.  The entire process may take 5-10 minutes to finish. 

```python
from pathlib import Path
import csv

session = requests.Session()

# find directories under data/urls not containing downloaded HTML files
# if your project involves downloading multiple snapshots for each URL, you need to adjust the logic here to check for the presence of HTML files for each timestamp you want to download.
url_dirs_to_download = [d for d in Path("data/urls").iterdir() if d.is_dir() and not any(f.suffix == ".html" for f in d.iterdir())]

for url_dir in url_dirs_to_download:
    cdx_file = url_dir / "cdx.csv"
    with open(cdx_file, 'r', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=' ')
        rows = list(reader)
        if len(rows) == 0:
            print(f"No snapshot found in {cdx_file}. Skipping.")
            continue
        # since we requested one snapshot for each URL, we can just take the first row
        first_row = rows[0]
        if first_row:
            url, timestamp = first_row[2], first_row[1]
            html_download = download_archived_snapshot(session, original_url=url, timestamp=timestamp)
            html_content = html_download['payload']
            html_file_path = cdx_file.parent / f"{timestamp}.html"
            with open(html_file_path, 'w', encoding='utf-8') as html_file:
                html_file.write(html_content)
            print(f"{url} @ {timestamp} saved to {html_file_path}")

session.close()
```

The code loops through each directory under `data/urls/` that does not yet contain an HTML file and reads the corresponding `cdx.csv` file to identify and download the snapshot. Once the download finishes, your `data` directory structure should look like this:

```bash
- data/
  - urls/
    - 3web.ne.jp/
      - 20000520054559.html
      - cdx.csv
    - asahi-net.or.jp/
      - 20000520065032.html
      - cdx.csv
    - ...
```

In total, you should have downloaded 41 HTML files. The Wayback Machine has no snapshots matching the query parameters for three URLs (sakura.ne.jp, dti.ne.jp, and isize.com). 

### Detecting Banner Ads by Dimension

Now that you have downloaded the web page snapshots, you can start identifying banner ads within them. In this lesson, you will use image dimensions as a proxy for identifying potential banner ads.

In the 1990s and early 2000s, it was a common practice among web developers to specify `height` and `width` attributes in `<img>` elements to allow browsers to render web page layouts before the images fully loaded.[^17] Around the same time, advertisers and ad networks began standardizing banner ad dimensions.[^18] In the United States, this effort was spearheaded by the [Internet Advertising Bureau (today Interactive Advertising Bureau)](https://web.archive.org/web/19980211031202/http://www.iab.net/advertise/content/adstandards.html) beginning in 1996. In Japan, a similar standardization effort was started by the [Japan Internet Advertising Association (JIAA)](https://web.archive.org/web/20010218112916/http://www.jiaa.org/act/contents99_2.html) in the late 1990s. The JIAA has been releasing its own banner ad dimension recommendations, with some dimensions not included in the IAB recommendations. 

The convergence of these two practices enables you to identify potential banner ads programmatically by looking for `<img>` tags with `width` and `height` attributes matching one of the known banner ad dimensions. In the lesson files, there is a CSV file named `banner-ad-dimensions.csv` which contains recommended banner dimensions from both IAB and JIAA.[^19] The CSV file looks like this:

| width | height | iab_name        | jiaa_name     | jiaa_name_ja         |
| ----- | ------ | --------------- | ------------- | -------------------- |
| 88    | 31     | Micro Button    |               |                      |
| 120   | 240    | Vertical Banner |               |                      |
| 120   | 90     | Button 1        | Regular Badge | レギュラーバッジ        |
| ...   | ...    | ...             | ...           | ...                  |

The following code first loads the data from `banner-ad-dimensions.csv` into a list named `banner_dimensions`. You will then define a function named `extract_ad_tags` that will find all `<img>` tags in a given HTML file with dimensions matching one of the known banner ad dimensions. You will also define an additional function named `ensure_absolute_url`. This function converts relative URLs sometimes found in `src` attributes of `<img>` tags into absolute URLs, which will enable you to download the ad image files. 

For each matching tag, you will extract the following information: 
 - The original ad image file URL in the `src` attribute.
 - The image dimensions specified in the `width` and `height` attributes.
 - The URL that the ad is linked to, found in the `href` attribute of its parent `<a>` element, if present. The values in the `href` attributes might be useful for historians looking to collect web pages that banner ads pointed to. 
 - The [alt text](https://en.wikipedia.org/wiki/Alt_attribute) in the `alt` attribute. 

```python
# load banner ad dimensions from banner-ad-dimensions.csv
with open('banner-ad-dimensions.csv', 'r') as file:
    reader = csv.DictReader(file)
    banner_dimensions = list(reader)  # Convert to list to read all rows

from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup

def ensure_absolute_url(src, base_url):
    # Process the source URL to ensure it is absolute.
    # If the src is relative, it will be made absolute using the base URL.
    base_url = f'http://{base_url}' if not base_url.startswith('http://') else base_url
    if not (urlparse(src).netloc):
        # If src is relative, make it absolute using the base URL
        src = urljoin(base_url, src)
    elif src.startswith('//'):
        # If src is protocol-relative, add the HTTP scheme
        src = f"http:{src}"
    return src

def extract_ad_tags(html_content, html_base_url, banner_dimensions):
    soup = BeautifulSoup(html_content, 'html.parser')
    img_tags = soup.find_all('img')
    
    extracted_ads = []

    for img in img_tags:
        w = img.get('width')
        h = img.get('height')
        try:
            width = int(w)
            height = int(h)
        except (TypeError, ValueError):
            continue  # skip non-numeric or missing dimensions

        for banner in banner_dimensions:
            if (width == int(banner['width']) and height == int(banner['height'])):
                src = img.get('src')
                src = ensure_absolute_url(src, html_base_url)
                ad_href = img.parent.get('href') if img.parent and img.parent.name == 'a' else None
                if ad_href:
                    ad_href = ensure_absolute_url(ad_href, html_base_url)
                alt = img.get('alt', '')
                extracted_ads.append({
                    'src': src,
                    'width': width,
                    'height': height,
                    'ad_href': ad_href,
                    'alt': alt
                })
                break  # stop checking once a match is found

    return extracted_ads
```

You can now use these functions to parse all downloaded HTML files. The code below loops through all downloaded HTML files and analyzes each file with the `extract_ad_tags` function. Information about each potential banner ad is added to the list `all_extracted_ad_tags`. The code records the original URL and capture timestamp of the web page containing each ad and assigns a unique numerical identifier to each detected tag, which will help you when downloading the image files.

```python
# Walk through the data directory and process each HTML file
html_files = Path("data/urls/").glob("*/*.html")

all_extracted_ad_tags = []

for html_file in html_files:
    timestamp = html_file.stem
    base_url = html_file.parent.name 
    print(f"Processing HTML file: {html_file} with timestamp: {timestamp}")
    # read the HTML content
    with open(html_file, 'r', encoding='utf-8') as file:
        html_content = file.read()
    extracted_ad_tags = extract_ad_tags(html_content, base_url, banner_dimensions)
    for ad in extracted_ad_tags:
        ad['web_page_snapshot_timestamp'] = timestamp
        ad['web_page_original_url'] = base_url
    all_extracted_ad_tags.extend(extracted_ad_tags)

# Add a unique identifier to each ad tag
for idx, ad in enumerate(all_extracted_ad_tags):
    ad['id'] = idx + 1
```

This process should only take a few seconds to finish. After running the code, you should have a list of dictionaries in `all_extracted_ad_tags`, with each dictionary containing information about a detected banner ad. To inspect the information you have extracted, you can print out an item in the list:

```python
from pprint import pprint
pprint(all_extracted_ad_tags[0])
```

The output should look like this (note that you may not see the same ad as the one below): 
```python
{'ad_href': 'http://www.freecom.ne.jp/',
 'alt': 'freecom',
 'height': 60,
 'id': 1,
 'src': 'http://freeweb.ne.jp/img/comfree.gif',
 'web_page_original_url': 'freeweb.ne.jp',
 'web_page_snapshot_timestamp': '20000519230330',
 'width': 468}
```

### Downloading Archived Snapshots of Banner Ad Images and Evaluating Temporal Coherence

You are now ready to use the information stored in `all_extracted_ad_tags` and the `download_archived_snapshot` function to download archived banner ad image files and evaluate their temporal coherence. 

First, you will define a function for evaluating temporal coherence. As discussed earlier in the lesson, the function compares the image capture date (in `memento-datetime` header), the image `Last-Modified` date, and the web page snapshot's timestamp to evaluate whether an image is temporally coherent with the web page snapshot. In this lesson, you will implement a simplified heuristic based on the paperby Ainsworth et al.[^7]: 

| Comparison of timestamps | Interpretation | Coherence evaluation result |
| --- | --- | --- |
| Image `Last-Modified` ≤ Web page snapshot timestamp ≤ Image capture date | The available evidence suggests that the image had not changed between the capture of the web page and the capture of the image. | Prima facie coherent |
| Web page snapshot timestamp < Image `Last-Modified` < Image capture date | The available evidence suggests that the image was modified after the web page was captured. | Prima facie violative |
| Image `Last-Modified` < Image capture date < Web page snapshot timestamp | The image was captured before the web page, but may have changed in the intervening period. | Possibly coherent |
| No `Last-Modified` header | There is insufficient information about when the image was last modified. | Probably violative |

For the purpose of this lesson, images without a `Last-Modified` header are classified as ‘Probably violative’. This header is often absent for images served by ad networks, which typically serve a new ad each time the web page loads.

Run the following code to implement this heuristic in a function named `calculate_coherence`:  

```python
from datetime import datetime

def calculate_coherence(image_capture_date, image_last_modified_date, web_page_snapshot_timestamp):
    if not image_last_modified_date:
        return "Probably Violative"
    try:
        image_capture_dt = datetime.strptime(image_capture_date, '%a, %d %b %Y %H:%M:%S %Z')
        image_last_modified_dt = datetime.strptime(image_last_modified_date, '%a, %d %b %Y %H:%M:%S %Z')
        web_page_snapshot_dt = datetime.strptime(web_page_snapshot_timestamp, '%Y%m%d%H%M%S')
    except ValueError as e:
        raise ValueError(f"Date parsing error: {e}")

    if image_last_modified_dt <= web_page_snapshot_dt <= image_capture_dt:
        return "Prima Facie Coherent"
    elif web_page_snapshot_dt < image_last_modified_dt < image_capture_dt:
        return "Prima Facie Violative"
    elif image_last_modified_dt < image_capture_dt < web_page_snapshot_dt:
        return "Possibly Coherent"
```

You are now ready to download the archived image file for each ad detected and evaluate its temporal coherence using the `calculate_coherence` function. The image download process should take 5-10 minutes to finish, depending on your computer’s internet connection. 

The code below loops through each ad tag stored in `all_extracted_ad_tags` and tries to download the corresponding image snapshot and store its metadata. If the image tag has not been processed yet, the code calls the `download_archived_snapshot` function. The rewrite modifier `im_` tells the Wayback Machine to return the image exactly as it was archived. At the same time, the code sets up a dictionary called `image_data_output` to store useful metadata about the image. 

When a download is successful — that is, when the server returns a `200` status code and the `Content-Type` header shows that the file is an image - the code determines the correct file extension (such as `.gif`, `.jpg`, or `.png`) from the header and saves the file in `data/images/[ad tag id]/image.[ad file extension]`. After saving the file, it evaluates whether the image is temporally coherent with the web page snapshot using the `calculate_coherence` function. The results are then stored in `image_data_output`.

If the download fails, the code still records the HTTP headers in `image_data_output` but does not save an image file. A failure might mean the Wayback Machine has not archived the ad, the ad is excluded from the Wayback Machine, or the server misleadingly reports success (HTTP 200 status code) while serving a non-image file such as an error page (sometimes called a “soft 404” [^20]). 

Finally, the code writes the contents of the `image_data_output` dictionary to a JSON file named `image-data.json` stored in `data/images/[ad id]/`. 

```python
import json

session = requests.Session()

for img_tag in all_extracted_ad_tags:
    id = img_tag.get('id')
    # check if the image has already been downloaded
    image_dir = Path(f"data/images/{id}/")
    image_data_path = image_dir / "image-data.json"
    
    if image_data_path.exists():
        print(f"Image data for ad ID {id} already exists at {image_data_path}.")
        continue

    src = img_tag['src']
    web_page_snapshot_timestamp = img_tag['web_page_snapshot_timestamp']

    download_image = download_archived_snapshot(session, src, web_page_snapshot_timestamp, rewrite_modifier="im_")

    headers = download_image["headers"]
    status_code = download_image["status_code"]
    content_type = headers.get("Content-Type", "")

    image_data_output = {
        "id": id,
        "image_src": src,
        "web_page_snapshot_timestamp": web_page_snapshot_timestamp,
        "web_page_original_url": img_tag.get('web_page_original_url'),
        "width": img_tag.get('width'),
        "height": img_tag.get('height'),
        "image_href": img_tag.get('ad_href'),
        "image_alt_text": img_tag.get('alt'),
        "image_snapshot_timestamp": None,
        "image_last_modified": None,
        "image_filetype": None,
        "status_code": status_code,
        "headers": headers,
        "coherence": None
    }
    
    if status_code == 200 and content_type.startswith("image"):
        image_filetype = content_type.split("/", 1)[-1] # this approach may not work for other file types
        image_file_path = image_dir / f"image.{image_filetype}"
        image_file_path.parent.mkdir(parents=True, exist_ok=True)

        image_data_output["image_filetype"] = image_filetype

        with open(image_file_path, "wb") as image_file:
            image_file.write(download_image["payload"])
        print(f"Image {id} downloaded and saved at {image_file_path}")

        # Retrieve headers for temporal coherence
        image_last_modified = headers.get("x-archive-orig-last-modified")
        image_capture_date = headers.get("memento-datetime")
        image_data_output["coherence"] = calculate_coherence(
            image_capture_date, image_last_modified, web_page_snapshot_timestamp
        )

        # Record parsed timestamps and filetype in yyyymmddhhmmss
        if image_capture_date:
            image_data_output["image_snapshot_timestamp"] = datetime.strptime(
                image_capture_date, "%a, %d %b %Y %H:%M:%S %Z"
            ).strftime("%Y%m%d%H%M%S")
        if image_last_modified:
            image_data_output["image_last_modified"] = datetime.strptime(
                image_last_modified, "%a, %d %b %Y %H:%M:%S %Z"
            ).strftime("%Y%m%d%H%M%S")
    else:
        print(f"Skipped ad ID {id}: status={status_code}, type={content_type!r}")

    # Save metadata regardless of download success
    image_data_path.parent.mkdir(parents=True, exist_ok=True)
    with open(image_data_path, "w", encoding="utf-8") as image_data_file:
        json.dump(image_data_output, image_data_file, ensure_ascii=False, indent=4)

session.close()
```

### Consolidating and Exploring the Dataset

After the download process finishes, you will be able to find the images in the directory `data/images`. You can now consolidate all the individual `image-data.json` files into a single JSON file to gain an overview of your dataset: 

```python
# consolidate the downloaded image data into a single JSON file
all_image_data = []
image_data_files = Path("data/images/").glob("*/image-data.json")
for image_data_file in image_data_files:
    with open(image_data_file, 'r', encoding='utf-8') as file:
        image_data = json.load(file)
        all_image_data.append(image_data)

# save consolidated image data to a single JSON file
with open('data/all_image_data.json', 'w', encoding='utf-8') as file:
    json.dump(all_image_data, file, ensure_ascii=False, indent=4)
```

The resulting aggregated JSON file can be found at `data/all_image_data.json`. Each object in the JSON file represents one detected `<img>` tag matching known banner ad dimensions, scraped from the downloaded HTML files, along with the metadata collected about the corresponding image and web page snapshots.

To explore the resulting dataset, you can use the HTML file named `banner-ad-explorer.html` provided in the lesson files, which displays the content of the JSON file in a gallery format. To use the HTML file, open your terminal and navigate to your working directory (the directory containing your notebook and the HTML file). Run the following command: 

```bash
python3 -m http.server 8000
```

Keep the terminal window open, and navigate to [http://localhost:8000/banner-ad-explorer.html](http://localhost:8000/banner-ad-explorer.html) in your web browser. The web page should display aggregated statistics about the scraped ads and the ad images themselves in a gallery format. When you have finished exploring the dataset, press `Ctrl+C` in your terminal to stop the server, and close the web page.

To illustrate how you might interpret the data collected using this workflow, we will discuss some observations based on the results we obtained when developing and testing this lesson. 

We found 42 `<img>` tags matching known banner ad dimensions across 41 downloaded web page snapshots. The most common formats are 88 x 31 (25 ads), 468 x 60 (7 ads) and 224 x 33 pixels (6 ads). The prevalence of the 224 x 33 format - a format included in the JIAA recommendations but not in the IAB recommendations - demonstrates the importance of adapting web scraping techniques to particular cultural and linguistic contexts. 

Most websites displayed ads hosted on their own domains or those of affiliated companies (e.g. biglobe.ne.jp showed an ad hosted on cplaza.ne.jp; both websites were owned by the company NEC; geocities.co.jp showed an ad hosted on Yahoo, which owned GeoCities). Only one website (goo.ne.jp) displayed ads from an external ad network (ad.jp.doubleclick.net), partially corroborating Aoki’s observation that Japanese websites of this period tended to display in-house ads.[^12] 

We were able to download archived snapshots of ad images for 32 out of the 42 detected image tags, but only 14 downloaded images were classified as temporally coherent with the web page snapshots they appear on. This low temporal coherence rate highlights the need for researchers to take a more critical approach when interpreting recomposed archived web pages accessed via the Wayback Machine. Note that although we technically managed to download two out of the three ad images hosted on ad.jp.doubleclick.net, the two images were both 1 x 1 GIFs. Given the large difference between the images’ capture timestamps and the web page snapshots’ timestamps, the two images are likely placeholders served by the ad network for inactive ads.

You may find that your download count does not match the results shown above. There are several possible reasons for this. If you did not manage to detect and download all the ads, you should first check the output of your code cells for potential download errors caused by network issues. It may also be possible that a website owner has requested the Wayback Machine to exclude archives of their site from public access since the publication of this lesson, in which case you may not be able to download the same number of ads as we did when we developed and tested the code. A sample of `all_image_data.json` is included in the lesson files for your reference.

## Limitations and Potential Improvements to the Scraping Code

The following sections discuss some of the limitations of the scraping code developed in this lesson and suggest ways in which you could extend or adapt the workflow for your own research.

### Handling Redirects, JavaScript, and Frames

Some archived web pages we scraped included features that prevented us from scraping banner ads. For instance, the [snapshot of nikkeibp.co.jp](https://web.archive.org/web/20000528235554/nikkeibp.co.jp) from `20000528235554` uses a [meta refresh](https://en.wikipedia.org/wiki/Meta_refresh) to redirect users to another web page, while the [snapshot of msn.co.jp](https://web.archive.org/web/20000520075751/msn.co.jp) from `20000520075751` relies on client-side JavaScript for redirection. Neither of these redirection mechanisms is handled by the scraper developed in this lesson. Similarly, the [snapshot of tcup.com](https://web.archive.org/web/20000511234036/http://www.tcup.com/) from `20000511234036` is a web page containing `<frame>` elements, which was a [controversial web design technique](https://en.wikipedia.org/wiki/Frame_(World_Wide_Web)) popular in that era. To detect ads appearing on this web page, you would need to scrape the content of each `<frame>` using the URL in its `src` attribute.

To better handle such cases, consider using a browser automation framework like [Selenium](https://www.selenium.dev/). However, these tools generally require more system resources and technical knowledge, and you should check whether following redirects or executing on-page redirects may introduce temporal inconsistencies. 

### Detecting and Scraping Non-Image Media Formats from the Late 1990s and Early 2000s

This lesson focused on scraping only image-based ads. However, many ads in the 1990s and early 2000s were made using [Flash](https://en.wikipedia.org/wiki/Adobe_Flash), a proprietary web media format. By modifying the BeautifulSoup scraping criteria, you can scrape a wide range of media formats on the Wayback Machine, including Flash. The same techniques for querying the CDX Server API querying and evaluating temporal coherence remain generally applicable across different media formats. 

In the late 1990s and early 2000s, two HTML tags were commonly used to embed non-image media: `<embed>` and `<object>`. These tags can be used to embed audio and video clips (e.g. MIDI, QuickTime, RealMedia, Windows Media), Flash/Shockwave content, Java applets, [VRML](https://en.wikipedia.org/wiki/VRML) worlds, and other plugin-based interactive media. 

During the [1990s browser wars](https://en.wikipedia.org/wiki/Browser_wars#First_browser_war_(1995%E2%80%932001)), `<embed>` was preferred by Netscape, while Microsoft and later W3C pushed the `<object>` tag as the standard container for web media. As a result, many web pages included both tags for cross-browser compatibility.[^21] The following is a real-life example illustrating how Flash content was usually embedded in web pages during that era:

```html
<object classid="clsid:D27CDB6E-AE6D-11cf-96B8-444553540000" codebase="http://active.macromedia.com/flash2/cabs/swflash.cab#version=4,0,0,0" id="zoom" width="400" height="45">
			<param name="movie" value="/flash/banner.swf"> 
			<param name="quality" value="high"> 
			<param name="bgcolor" value="#FFFFFF"> 
			<embed src="/flash/banner.swf" quality="high" bgcolor="#FFFFFF" width="400" height="45" type="application/x-shockwave-flash" pluginspage="http://www.macromedia.com/shockwave/download/index.cgi?P1_Prod_Version=ShockwaveFlash">
</object>
```

The above example is taken from the [snapshot of www.mazdausa.com (with the `id_` rewrite modifier) captured on August 15, 2000](https://web.archive.org/web/20000815053327id_/http://www.mazdausa.com/). Here, the URL of the Flash movie appears in both the `value` attribute of the `<param name="movie">` tag under the parent `<object>` tag and the `src` attribute on the nested `<embed>` tag. 

Note that the Wayback Machine now employs [Ruffle](https://ruffle.rs/), a JavaScript-based Flash Player emulator that enables the playback of Flash content on archived web pages. If you [access the same snapshot without the `id_` modifier](https://web.archive.org/web/20000815053327/http://www.mazdausa.com/), you will see that the Flash movie is playable in the browser, and you can actually download the Flash movie by right-clicking on it and selecting "Download .swf". 

If you want to download Flash content in your scraping script, you should add the `oe_` replay modifier to the URL to ensure that the Wayback Machine returns the [original Flash file](https://web.archive.org/web/20000815053327oe_/http://www.mazdausa.com/flash/banner.swf) instead of [an HTML page containing the movie being played in the Ruffle emulator](https://web.archive.org/web/20000815053327/http://www.mazdausa.com/flash/banner.swf). 

While Flash is now supported via Ruffle on the Wayback Machine, the vast majority of older embedded media formats still require emulation of legacy software for proper playback on modern computers. The digital preservation activist organization ArchiveTeam maintains a [wiki of file formats](http://justsolve.archiveteam.org/wiki/Main_Page) that you may find useful for identifying obsolete or arcane file formats.

### Deduplicating with Image File Hash and Using a Database to Manage Scraping

In this lesson, you requested only one web page snapshot for each of the 44 historical URLs to look for banner ads. If you are scraping banner ads from a larger set of historical URLs, chances are you will encounter identical ads appearing on different web page snapshots across time. To reduce redundancy and obtain additional insights about how banner ads circulated across different websites or ad networks, you can calculate a file [hash (such as MD5 or SHA1)](https://en.wikipedia.org/wiki/Hash_function) for each ad image as an identifier to identify identical image files. This would allow you to group, count, or map each image's occurrences across multiple pages and time periods.

Larger-scale scraping projects may also benefit from using a database like SQLite to manage scraping. Using a database can make it easier to track the scraping process and enable quicker and more complex queries of the scraped data. By using a database, you can create a more scalable and efficient workflow for large-scale projects.

## Concluding Remarks

You should now have a basic understanding of how the Wayback Machine works behind the scenes, which is crucial for developing a web archive scraping workflow that takes temporal coherence and other technical caveats into consideration.

The case study also demonstrated how knowledge about past web authoring practices can guide you in scraping web resources and why it is important to adapt web scraping techniques to local web authoring conventions and contexts.

Scraping archived web content is usually a process full of exceptions, surprises, and edge cases. As you develop your own workflows, it is important to balance efficiency with care: decide which trade-offs are acceptable for your research goals, design your scraping workflows in ways that minimize unnecessary strain on the archive’s servers, and remain mindful of the ethical and legal implications of reusing and publishing archived materials.  

## Useful Resources

The [Python library wayback](https://github.com/edgi-govdata-archiving/wayback) packages a number of useful CDX Server API features into Python functions, which you can use in your own scraping projects.

The Memento Framework is a standardized HTTP-based protocol that adds a "datetime" dimension for serving web content. It also provides a technical vocabulary for web archive concepts. Memento support is available in many web archives, including the Wayback Machine. For more information, check out [RFC7089](https://datatracker.ietf.org/doc/html/rfc7089).

HTML reference books published in the late 1990s and early 2000s are incredibly helpful for understanding past web authoring practices. Many of these books are available to borrow in full text [on the Internet Archive](https://archive.org/search?query=subject%3A%22HTML+%28Document+markup+language%29%22). 

## Endnotes

[^1]: On ethical considerations when using web archives for historical research, see Jimmy Lin, Ian Milligan, Douglas W. Oard, Nick Ruest, and Katie Shilton. "We could, but should we? Ethical considerations for providing access to GeoCities and other historical digital collections." In Proceedings of the 2020 Conference on Human Information Interaction and Retrieval, pp. 135-144. 2020. 

[^2]: For a collection of fair use and fair dealing laws around the globe, see Jonathan Band and Jonathan Gerafi. “THE FAIR USE/FAIR DEALING HANDBOOK.” Joint PIJIP/TLS Research Paper Series, November 1, 2024. https://digitalcommons.wcl.american.edu/research/141.

[^3]: The term "Wayback Machine" originally referred to the Internet Archive’s browsing service for its web archives. Today, the term is largely synonymous with the Internet Archive's web archive service itself, which is also how we use the term in this lesson. The Internet Archive is one of the many organizations archiving the web. For a history of web archiving, see Ian Milligan, Averting the Digital Dark Age: How Archivists, Librarians, and Technologists Built the Web a Memory, 1st ed. (Baltimore: Johns Hopkins University Press, 2024).

[^4]: In this lesson, we follow the terminology used in the Wayback Machine's interface to describe web archive concepts. The Wayback Machine sometimes uses the word "capture" as a noun, which is equivalent in meaning to "snapshot". For a more rigorous vocabulary of web archive concepts, see [RFC7089: HTTP Framework for Time-Based Access to Resource States -- Memento](https://www.rfc-editor.org/rfc/rfc7089.html).

[^5]: Sawood Alam and Mark Graham, “CDX Summary: Web Archival Collection Insights,” in Linking Theory and Practice of Digital Libraries: 26th International Conference on Theory and Practice of Digital Libraries (TPDL 2022), Padua, Italy, September 20–23, 2022, Proceedings (Cham: Springer-Verlag, 2022), 297–305, https://doi.org/10.1007/978-3-031-16802-4_25

[^6]: On technical limitations of web archives, see Niels Brügger, “Web History and Social Media,” in The SAGE Handbook of Social Media, ed. Jean Burgess, Alice Marwick, and Thomas Poell (London: SAGE, 2018), https://doi.org/10.4135/9781473984066; and Ian Milligan, History in the Age of Abundance?: How the Web Is Transforming Historical Research (Montreal; Kingston; London; Chicago: McGill-Queen’s University Press, 2019).

[^7]: Scott G. Ainsworth, Michael L. Nelson, and Herbert Van de Sompel, “A Framework for Evaluation of Composite Memento Temporal Coherence,” arXiv, October 5, 2014, https://doi.org/10.48550/arXiv.1402.0928. 

[^8]: The term "rewrite modifier" is taken from John Berlin, Mat Kelly, Michael L. Nelson, and Michele C. Weigle. "To re-experience the Web: a framework for the transformation and replay of archived Web pages." ACM Transactions on the Web 17, no. 4 (2023): 1-49. 

[^9]: See the [pywb project documentation](https://pywb.readthedocs.io/en/latest/manual/rewriter.html) for a list of rewrite modifiers and their uses. pywb is the successor of the Wayback/OpenWayback software powering the Wayback Machine, but the information generally applies to the Wayback Machine as well. 

[^10]: For a history of banner ads and the ad network industry, see Matthew Crain, Profit over Privacy: How Surveillance Advertising Conquered the Internet (Minneapolis: University of Minnesota Press, 2021); and Robert W. Gehl “Standardizing Social Media: Technical Standards, the Interactive Advertising Bureau, and the Rise of Social Media Templates.” In Reverse Engineering Social Media: Software, Culture, and Political Economy in New Media Capitalism, 92–116. Temple University Press, 2014. 

[^11]: Richard Lewei Huang and Yufeng Zhao, “A Dataset of Late 1990s and Early 2000s Web Banner Ads on Chinese- and English-Language Web Pages,” Journal of Open Humanities Data 10, no. 1 (January 3, 2024), https://doi.org/10.5334/johd.164.

[^12]: Kumiko Aoki, “Cultural Differences in E-Commerce: A Comparison between the U.S. and Japan,” First Monday 5, no. 11 (November 5, 2000), https://doi.org/10.5210/fm.v5i11.802.

[^13]: The documentation is technically for the Internet Archive's Archive-It service, but the information generally applies to the Wayback Machine as well. 

[^14]: At the time of writing, the Wayback Machine’s rate-limit thresholds are not officially published, though there is a [GitHub issue](https://github.com/edgi-govdata-archiving/wayback/issues/137#issuecomment-1845803523)in the GitHub repository for the Python library `wayback` citing Internet Archive employees who confirm the existence of rate limiting measures. These rate-limit thresholds are subject to change. You can consult discussions in the repository for information about reported rate limits and recommended request frequencies. The code developed in this lesson uses delays between requests to reduce the risk of exceeding these limits, and the request frequency was set well below the thresholds reported at the time of development.

[^15]: The parameters of the `@retry` decorator are set based on our experience when developing the lesson. You may need to adjust these parameters according to your own needs and the Wayback Machine's current rate-limiting measures. For more information, see [the Tenacity documentation](https://tenacity.readthedocs.io/en/latest/).

[^16]: For more information about sessions in Requests, see [the Requests documentation](https://requests.readthedocs.io/en/latest/user/advanced/#session-objects).

[^17]: Thomas A. Powell, “Chapter 5: HTML and Images,” in HTML: The Complete Reference, 3rd ed. (New York: Osborne/McGraw-Hill, 2001), 184.

[^18]: Ramon Lobato and Julian Thomas, “Formats and Formalization in Internet Advertising,” in Format Matters: Standards, Practices, and Politics in Media Cultures, ed. Marek Jancovic, Axel Volmar, and Alexandra Schneider (Lüneburg: meson press, 2020).

[^19]: The list of JIAA-recommended ad dimensions is adapted from Kenji Tada, Zukai Intānetto Kōkoku: Jitsumu ni kakasenai kihonteki na chishiki kara, kōka sokutei no saishin jōhō made [図解インターネット広告：実務にかかせない基本的な知識から、効果測定の最新情報まで] (Tokyo: Shōeisha, February 15, 2005). The IAB dimensions are from [https://web.archive.org/web/20000311040541/http://www.iab.net/iab_banner_standards/bannersizes.html](https://web.archive.org/web/20000311040541/http://www.iab.net/iab_banner_standards/bannersizes.html)

[^20]: Luis Meneses, Richard Furuta, and Frank Shipman. "Identifying “Soft 404” error pages: analyzing the lexical signatures of documents in distributed collections." In International Conference on Theory and Practice of Digital Libraries, pp. 197-208. Berlin, Heidelberg: Springer Berlin Heidelberg, 2012.

[^21]: Elizabeth Castro, “Chapter 17: Multimedia,” in HTML for the World Wide Web (Berkeley: Peachpit Press, 2003), 293–312.
