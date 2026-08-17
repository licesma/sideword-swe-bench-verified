---
style: plain
---

## <module> {doc}
Allow `MathJax`_ to be used to display math in Sphinx's HTML writer.

This requires the MathJax JavaScript library on your webserver/computer.

.. _MathJax: https://www.mathjax.org/


## MATHJAX_URL {lead}
more information for mathjax secure url is here:
https://docs.mathjax.org/en/latest/start.html#secure-access-to-the-cdn

## html_visit_displaymath#if:node['number'] {lead}
necessary to e.g. set the id property correctly

## html_visit_displaymath#if:len(parts) > 1~1 {trail}
Add alignment if there are more than 1 equation

## html_visit_displaymath#for:i, part in enumerate(parts)/if:i < len(parts) - 1 {trail}
append new line if not the last equation

## html_visit_displaymath#if:len(parts) > 1~2 {trail}
Add alignment if there are more than 1 equation

## install_mathjax#if:app.registry.html_assets_policy == 'always' or domain.has_equations(pagename)/if:app.config.mathjax2_config {lead}
Enable mathjax only if equations exists

## install_mathjax#if:app.registry.html_assets_policy == 'always' or domain.has_equations(pagename)/if:'async' not in options and 'defer' not in options/if:app.config.mathjax3_config/assign:options['defer'] {lead}
Load MathJax v3 via "defer" method

## install_mathjax#if:app.registry.html_assets_policy == 'always' or domain.has_equations(pagename)/if:'async' not in options and 'defer' not in options/if:app.config.mathjax3_config/else/assign:options['async'] {lead}
Load other MathJax via "async" method
