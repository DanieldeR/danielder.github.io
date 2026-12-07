// Markdown content negotiation for AI agents.
// A request that asks for markdown (Accept: text/markdown) gets the markdown version of the page:
//   /         -> /llms.txt  (everything about Daniel: full resume, talks, writing, books)
//   /resume/  -> /resume.md (the full resume)
// Every other request, including normal browsers, is untouched.

export const config = { matcher: ["/", "/index.html", "/resume", "/resume/", "/resume/index.html"] };

const MARKDOWN_FOR = {
  "/": "/llms.txt",
  "/index.html": "/llms.txt",
  "/resume": "/resume.md",
  "/resume/": "/resume.md",
  "/resume/index.html": "/resume.md",
};

export default async function middleware(request) {
  const accept = request.headers.get("accept") || "";
  if (!/text\/markdown/i.test(accept)) return; // not asking for markdown: serve the HTML page

  const url = new URL(request.url);
  const target = MARKDOWN_FOR[url.pathname];
  if (!target) return;

  const upstream = await fetch(new URL(target, url.origin));
  if (!upstream.ok) return; // fall back to the HTML page

  return new Response(upstream.body, {
    status: 200,
    headers: {
      "Content-Type": "text/markdown; charset=utf-8",
      "Vary": "Accept",
      "Cache-Control": "public, max-age=0, must-revalidate",
      "Link": `<${url.origin}${target}>; rel="alternate"; type="text/markdown"`,
    },
  });
}
