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
