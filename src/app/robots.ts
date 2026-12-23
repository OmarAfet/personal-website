import type { MetadataRoute } from "next";
import { url } from "@/lib/site";

// Every crawler, search and AI alike, may read every page. Crawlers read
// robots.txt only at the domain root, so it lists the sitemaps of the zones
// (next.config.mjs) too.
export default function robots(): MetadataRoute.Robots {
  return {
    rules: { userAgent: "*", allow: "/" },
    sitemap: [
      url("/sitemap.xml"),
      url("/ctf-writeups/sitemap.xml"),
      url("/coderhub/sitemap.xml"),
    ],
  };
}
