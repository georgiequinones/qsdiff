# qsdiff

Hand one query string with a repeated `SAMLResponse` to 11 common ways of reading query params across Python, Node, Go and .NET, and see what each one returns.

This is the mechanic behind CVE-2026-160694 (ITfoxtec.Identity.Saml2 < 4.23.1, fixed in 4.23.1): the signature is checked over one reading of an HTTP-Redirect query and the message comes from another. **This repo does not reproduce ITfoxtec.** It measures the parser disagreement that class of bug lives on, using dummy values (`AAA` / `BBB`), and ships a strict reader that refuses ambiguous input.

Writeup on the CVE: https://blog.ostorlab.co/itfoxtec-saml2-signature-bypass-cve-2026-160694.html

## Result (Python 3.13.5 · v24.24.0 · go1.27.3 · 8.0.428)

![matrix](results/matrix.png)

| reader | dup | enc-key | case | semicolon | plus-space |
|---|---|---|---|---|---|
| .NET HttpUtility.ParseQueryString[k] | AAA,BBB | AAA,BBB | AAA,BBB | AAA;SAMLResponse=BBB | AAA |
| ASP.NET Core QueryHelpers (StringValues.ToString) | AAA,BBB | AAA,BBB | AAA,BBB | AAA;SAMLResponse=BBB | AAA |
| ASP.NET Core QueryHelpers [k][0] | AAA | AAA | AAA | AAA;SAMLResponse=BBB | AAA |
| go url.ParseQuery().Get | AAA | AAA | AAA | ERROR: invalid semicolon separator in query | AAA |
| go url.ParseQuery()[k] (all) | AAA,BBB | AAA,BBB | AAA | ERROR: invalid semicolon separator in query | AAA |
| node URLSearchParams.get | AAA | AAA | AAA | AAA;SAMLResponse=BBB | AAA |
| node Object.fromEntries(URLSearchParams) | BBB | BBB | AAA | AAA;SAMLResponse=BBB | AAA |
| node querystring.parse | AAA,BBB | AAA,BBB | AAA | AAA;SAMLResponse=BBB | AAA |
| python parse_qs[k][0] | AAA | AAA | AAA | AAA;SAMLResponse=BBB | AAA |
| python dict(parse_qsl)[k] | BBB | BBB | AAA | AAA;SAMLResponse=BBB | AAA |
| python parse_qs[k] (all) | AAA,BBB | AAA,BBB | AAA | AAA;SAMLResponse=BBB | AAA |

For a plain duplicate (`dup`), the 11 readers return three different answers: first value (4), last value (2), or both joined with a comma (5).
`HttpUtility.ParseQueryString` and ASP.NET Core `QueryHelpers` match keys case-insensitively, so `samlresponse=` merges into `SAMLResponse`. None of the Python, Node or Go readers here do that.
Go's `net/url` rejects `;`. Everything else treats it as part of the value.

## Guard

`guard/samlq_guard.py` parses the raw query once. It rejects `;`, duplicate SAML keys, percent-encoded or case/space-variant spellings of those keys, and requests that carry both SAMLRequest and SAMLResponse. It returns the decoded values **and** the raw signed octets (SAML bindings §3.4.4.1), so what you verify is what you read.

```
cd guard && python3 -m unittest -v test_guard
```

## Run

```
./run.sh   # needs python3 + matplotlib, node, go, dotnet 8
```

Same checklist for any library: find every place that reads the query, and confirm the signature check and the message reader use the same parse.
