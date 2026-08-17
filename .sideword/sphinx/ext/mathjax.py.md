---
style: plain
---

## <module> {doc}

    sphinx.ext.mathjax
    ~~~~~~~~~~~~~~~~~~

    Allow `MathJax <https://www.mathjax.org/>`_ to be used to display math in
    Sphinx's HTML writer -- requires the MathJax JavaScript library on your
    webserver/computer.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## html_visit_displaymath#if:node['number'] {lead}
necessary to e.g. set the id property correctly

## html_visit_displaymath#if:len(parts) > 1~1 {trail}
Add alignment if there are more than 1 equation

## html_visit_displaymath#for:i, part in enumerate(parts)/if:i < len(parts) - 1 {trail}
append new line if not the last equation

## html_visit_displaymath#if:len(parts) > 1~2 {trail}
Add alignment if there are more than 1 equation

## install_mathjax#if:domain.has_equations()/assign:options {lead}
Enable mathjax only if equations exists

## setup#call:app.add_config_value~1 {lead}
more information for mathjax secure url is here:
https://docs.mathjax.org/en/latest/start.html#secure-access-to-the-cdn
