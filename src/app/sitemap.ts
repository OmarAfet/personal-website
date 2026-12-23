import type { MetadataRoute } from "next";
import stats from "@/data/stats.json";
import { pagePath, pages, url } from "@/lib/site";

// Every page of this app. The zones (/ctf-writeups, /coderhub) have their own
// sitemaps, which robots.txt lists.
export default function sitemap(): MetadataRoute.Sitemap {
  const lastModified = stats.fetchedAt;
  return pages.map((page) => ({
    url: url(pagePath(page)),
    lastModified,
    priority: page === "index" ? 1 : 0.5,
  }));
}
