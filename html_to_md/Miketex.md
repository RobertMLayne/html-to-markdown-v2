 - MiKTeX Docs





[![MiKTeX](/images/miktex2022.svg)](/)




* [MANUAL](/manual/)
* [FAQ](/faq/)

This website uses cookies to personalize content and ads. [Learn More](/privacy)

Accept

* Prev
* Up
* [Next](preface.html)

MiKTeX Manual
=============

Revision 4.6
------------

### Christian Schenk

Copyright © 2025 Christian Schenk

Permission is granted to make and distribute verbatim copies of
this manual provided the copyright notice and this permission notice
are preserved on all copies.

Permission is granted to copy and distribute modified versions
of this manual under the conditions for verbatim copying, provided
that the entire resulting derived work is distributed under the terms
of a permission notice identical to this one.

Permission is granted to copy and distribute translations of
this manual into another language, under the above conditions for
modified versions, except that this permission notice may be stated in
a translation approved by the Free Software Foundation.

---

**Table of Contents**

[About this Document](preface.html)

[I. User Guide](userguide.html)
:   [1. Introduction](intro.html)
    :   [About this Manual](intro.html#aboutmanual)

        [About MiKTeX](about.html)

        [How to Get MiKTeX](howtoget.html)

        [Give Back](registering.html)

        [The MiKTeX Project Page](projectpage.html)

        [Documentation](otherdoc.html)

    [2. Installing MiKTeX](installing.html)
    :   [Windows](installing.html#installwin)

        [macOS](installmac.html)

        [Linux](installunx.html)

    [3. Using MiKTeX](localguide.html)
    :   [Getting Started](localguide.html#gettingstarted)

        [Unique TeX features](texfeatures.html)
        :   [Automatic Package Installation](texfeatures.html#autoinstalloptions)

            [Finding out Package Usages](texfeatures.html#recpkgusg)

            [Specifying Additional Input Directories](texfeatures.html#includedirectory)

            [Specifying the Directory for Auxiliary Files](texfeatures.html#auxdirectory)

        [**texify**: The MiKTeX Compiler Driver](texifying.html)

        [Printing](printing.html)
        :   [Using a Viewer to Print DVI/PDF Files](printing.html#id737140)

            [Using **mtprint** to Print DVI Files](printing.html#id737191)

    [4. Maintenance](configuring.html)
    :   [Refreshing the File Name Database](configuring.html#fndbupdate)

        [Setting the Preferred Paper Format](papersize.html)

        [Installing Updates](updating.html)

        [Automatic Package Installation](autoinstall.html)

        [Integrating Local Additions](localadditions.html)

    [5. Advanced Topics](advanced.html)
    :   [Managing Font Map Files](advanced.html#psfonts)

        [Changing TEXMF run-time parameters](runtimeparams.html)

[II. Reference](reference.html)
:   [6. Programs](programs.html)
    :   [miktex-bibtex](miktex-bibtex.html) — make a bibliography for LaTeX

        [miktex-dvicopy](miktex-dvicopy.html) — produce modified copy of DVI file

        [miktex-dvips](miktex-dvips.html) — convert a DVI file to PostScript

        [findtexmf](findtexmf.html) — search files in MiKTeX directories

        [miktex-gftodvi](miktex-gftodvi.html) — make proof sheets from generic font files

        [initexmf](initexmf.html) — MiKTeX configuration utility

        [miktex-filesystem](miktex-filesystem.html) — watch the file system

        [miktex-filetypes](miktex-filetypes.html) — manage Windows filetypes

        [miktex-fndb](miktex-fndb.html) — manage the MiKTeX file name database

        [miktex-fontmaps](miktex-fontmaps.html) — manage PDF/PostScript font maps

        [miktex-formats](miktex-formats.html) — manage TeX formats

        [miktex-links](miktex-links.html) — manage links from scripts and formats to executables

        [miktex-languages](miktex-languages.html) — manage LaTeX language definitions

        [miktex-luatex](miktex-luatex.html) — an extended version of pdfTeX using Lua as an embedded scripting language

        [miktex-mf](miktex-mf.html) — METAFONT, a language for font and logo design

        [miktex-mpost](miktex-mpost.html) — MetaPost, a system for creating graphics

        [miktex-packages](miktex-packages.html) — manage MiKTeX packages

        [miktex-repositories](miktex-repositories.html) — manage MiKTeX package repositories

        [miktex](miktex.html) — One MiKTeX Utility

        [miktexsetup](miktexsetup.html) — MiKTeX setup utility

        [mpm](mpm.html) — MiKTeX package manager

        [mthelp](mthelp.html) — MiKTeX help utility

        [mtprint](mtprint.html) — MiKTeX print utility

        [miktex-pdftex](miktex-pdftex.html) — DVI/PDF output from TeX

        [setupwiz](setupwiz.html) — MiKTeX setup wizard

        [miktex-tex](miktex-tex.html) — text formatting and typesetting

        [texify](texify.html) — MiKTeX compiler driver

        [miktex-xetex](miktex-xetex.html) — Unicode-based TeX engine

    [7. Files](files.html)
    :   [miktex.ini](miktex.ini.html) — MiKTeX configuration data store

        [pdftex.cfg](pdftex.cfg.html) — configuration settings for MiKTeX-pdfTeX

    [8. Environment variables](envvars.html)

    [9. Trace Streams](tracestreams.html)

    [10. Run-Time Defaults](defaults.html)
    :   [All MiKTeX Programs](defaults.html#miktexconfig)

        [BibTeX](bibtexdefaults.html)

        [All TeXMF Programs](texmfdefaults.html)

        [All TeX Programs](texdefaults.html)

        [pdfTeX](pdftexdefaults.html)

        [METAFONT & MetaPost](mpmfdefaults.html)

        [METAFONT](mfdefaults.html)

        [MetaPost](mpostdefaults.html)

[Index](idx.html)