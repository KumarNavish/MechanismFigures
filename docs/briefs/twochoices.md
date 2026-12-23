# Figure brief: why looking at two queues is enough
Paper figure 1, 180 mm wide, at most 110 mm high. Audience: engineers who spread requests over servers and send each request to a random server.
Facts (n requests are put on n servers, one after another).
- One choice: each request goes to a random server. The fullest server gets about ln n / ln ln n requests.
- Two choices: each request looks at two random servers and goes to the emptier one. The fullest server gets about ln ln n / ln 2 requests, plus a small constant (Azar, Broder, Karlin, Upfal 1994).
- Why: to reach height h+1, a request must hit two servers that both already have h. If a share p has at least h, only about p squared reaches h+1. Squaring again and again makes the share vanish at once.
- A third or fourth choice brings little more.
You may run it. State what you ran.
The reader must understand why the second look helps so much, and see the theory come true in the run.
