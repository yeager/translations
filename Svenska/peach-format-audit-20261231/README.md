# Peach format audit

Live Swedish PO exports were checked for interpolation variables, printf tokens and a limited set of HTML-like tags. The remaining four tag warnings were inspected and refer to literal code placeholders or regular-expression syntax. They are not evidence of broken HTML.

The glossary PO export returned HTTP 400 and was not checked. This audit does not establish semantic accuracy or validate every possible formatting syntax.
