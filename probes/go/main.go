package main
import ("encoding/json";"fmt";"net/url";"os";"strings")
type C struct{ ID string `json:"id"`; Q string `json:"q"` }
func main(){
  b,_ := os.ReadFile(os.Args[1]); var cs []C; json.Unmarshal(b,&cs); K := "SAMLResponse"
  get := map[string]any{}; all := map[string]any{}
  for _,c := range cs {
    v, err := url.ParseQuery(c.Q)
    if err != nil { get[c.ID] = "ERROR: "+strings.SplitN(err.Error(),":",2)[0]; all[c.ID] = get[c.ID]; continue }
    if x, ok := v[K]; ok { get[c.ID] = x[0]; all[c.ID] = strings.Join(x, ",") } else { get[c.ID] = nil; all[c.ID] = nil }
  }
  o,_ := json.Marshal(map[string]any{"go url.ParseQuery().Get": get, "go url.ParseQuery()[k] (all)": all}); fmt.Println(string(o))
}
