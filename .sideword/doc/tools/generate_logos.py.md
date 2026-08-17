---
style: plain
---

## poisson_disc_sample {doc}
Find positions using poisson-disc sampling.

## poisson_disc_sample#assign:rng {lead}
See http://bost.ocks.org/mike/algorithms/

## poisson_disc_sample#assign:key {lead}
Cache the results

## poisson_disc_sample#assign:start {lead}
Start at a fixed point we know will work

## poisson_disc_sample#while:queue/assign:s_idx {lead}
Pick a sample to expand from

## poisson_disc_sample#while:queue/for:i in range(candidates)/assign:coords {lead}
Generate a candidate from this sample

## poisson_disc_sample#while:queue/for:i in range(candidates)/assign:in_array {lead}
Check the three conditions to accept the candidate

## poisson_disc_sample#while:queue/for:i in range(candidates)/if:in_array and in_ring/call:samples.append {lead}
Accept the candidate

## poisson_disc_sample#while:queue/if:(i + 1) == candidates/call:queue.pop {lead}
We've exhausted the particular sample

## logo#call:ax.set {lead}
Square, invisible axes with specified limits to center the logo

## logo#assign:radius {lead}
Magic numbers for the logo circle

## logo#assign:x {lead}
Full x and y grids for a gaussian curve

## logo#assign:x0 {trail}
Magic number

## logo#assign:n {lead}
Vertical distances between the PDF curves

## logo#assign:pdfs {lead}
Compute the PDF curves with vertical offsets

## logo#call:pdfs.insert {lead}
Add in constants to fill from bottom and to top

## logo#assign:colors {lead}
Color gradient

## logo#assign:bg {lead}
White fill between curves and around edges

## logo#assign:fg {lead}
Clipping artist (not shown) for the interior elements

## logo#if:ring {lead}
Ring artist to surround the circle (optional)

## logo#if:hist_mean {lead}
Add histogram bars

## logo#if:hist_mean/assign:use {lead}
Magic number to avoid tiny sliver of bar on edge

## logo#for:i, pdf in enumerate(pdfs[1:], 1) {lead}
Add each smooth PDF "wave"

## logo#if:scatter {lead}
Add scatterplot in top wave area

## <module>#if:__name__ == "__main__"/for:bg in ["white", "light", "dark"]/assign:fig, ax {lead}
------------------------------------------------------------------------ #

## <module>#if:__name__ == "__main__"/for:bg in ["white", "light", "dark"]/assign:fig, axs~1 {lead}
------------------------------------------------------------------------ #

## <module>#if:__name__ == "__main__"/for:bg in ["white", "light", "dark"]/assign:fig, axs~2 {lead}
------------------------------------------------------------------------ #
