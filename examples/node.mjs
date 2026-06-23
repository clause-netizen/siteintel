// SiteIntel — detect a website's tech stack in Node.js.  Run: RAPIDAPI_KEY=xxx node examples/node.mjs [url]
const HOST = "siteintel.p.rapidapi.com";   // copy the exact host from your RapidAPI listing
const url  = process.argv[2] || "https://stripe.com";

const res = await fetch(`https://${HOST}/v1/analyze?url=${encodeURIComponent(url)}`, {
  headers: { "X-RapidAPI-Key": process.env.RAPIDAPI_KEY, "X-RapidAPI-Host": HOST },
});
if (!res.ok) throw new Error(`SiteIntel ${res.status}: ${await res.text()}`);
const data = await res.json();
console.log("Tech:", data.detected_tech);
console.log("Title:", data.title);
console.log("Emails:", data.emails);
