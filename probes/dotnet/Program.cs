using System.Text.Json; using System.Web; using Microsoft.AspNetCore.WebUtilities;
var cases = JsonDocument.Parse(File.ReadAllText(args[0])).RootElement; const string K = "SAMLResponse";
var a = new Dictionary<string, string?>(); var b = new Dictionary<string, string?>(); var c2 = new Dictionary<string, string?>();
foreach (var c in cases.EnumerateArray()) {
  var id = c.GetProperty("id").GetString()!; var q = c.GetProperty("q").GetString()!;
  try { a[id] = HttpUtility.ParseQueryString(q)[K]; } catch (Exception e) { a[id] = "ERROR: " + e.GetType().Name; }
  try { var d = QueryHelpers.ParseQuery("?" + q); b[id] = d.TryGetValue(K, out var sv) ? sv.ToString() : null; c2[id] = d.TryGetValue(K, out var sv2) ? sv2[0] : null; } catch (Exception e) { b[id] = c2[id] = "ERROR: " + e.GetType().Name; }
}
Console.WriteLine(JsonSerializer.Serialize(new Dictionary<string, object> {
  [".NET HttpUtility.ParseQueryString[k]"] = a, ["ASP.NET Core QueryHelpers (StringValues.ToString)"] = b, ["ASP.NET Core QueryHelpers [k][0]"] = c2 }));
