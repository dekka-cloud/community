// Checks every post's folder, front matter, images and files, so a reviewer only has to read the writing.
// Run it with `npm run check`. Errors fail the check; warnings ask the author and reviewer to look again.
import { readdirSync, readFileSync, statSync, existsSync } from "node:fs";
import path from "node:path";
import { parse } from "yaml";

const ROOT = path.join(import.meta.dirname, "..", "posts");
const KINDS = ["guide", "benchmark", "explainer", "story", "ai-tutorial", "migration", "perspective", "event"];
const IMAGE = /\.(png|jpe?g|webp|gif)$/i;
const MB = 1024 * 1024;

let errors = 0;
let warnings = 0;
const error = (file, message) => {
  errors++;
  console.log(`::error file=${file}::${message}`);
};
const warn = (file, message) => {
  warnings++;
  console.log(`::warning file=${file}::${message}`);
};

function filesIn(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
    const full = path.join(dir, e.name);
    return e.isDirectory() ? filesIn(full) : [full];
  });
}

/** The Markdown with code removed, so examples inside code blocks aren't mistaken for HTML or links. */
function prose(body) {
  return body.replace(/^(```|~~~)[\s\S]*?^\1/gm, "").replace(/`[^`\n]*`/g, "");
}

function checkFrontMatter(file, data) {
  const text = (key, max) => {
    const value = data[key];
    if (typeof value !== "string" || !value.trim()) return error(file, `Add \`${key}\` to the front matter.`);
    if (value.length > max) error(file, `\`${key}\` is ${value.length} characters long; keep it to ${max}.`);
  };
  text("title", 120);
  text("summary", 300);
  text("ai", 300);
  text("ties", 300);
  if (!KINDS.includes(data.kind)) error(file, `\`kind\` must be one of ${KINDS.join(", ")}.`);
  const author = data.author ?? {};
  if (typeof author.name !== "string" || !author.name.trim()) error(file, "Add `author.name` to the front matter.");
  if (typeof author.github !== "string" || !/^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$/.test(author.github))
    error(file, "`author.github` must be your GitHub username.");
  const published = data.published instanceof Date ? data.published.toISOString().slice(0, 10) : data.published;
  if (typeof published !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(published) || Number.isNaN(Date.parse(published)))
    error(file, "`published` must be a date written as YYYY-MM-DD.");
  if (typeof data.language !== "string" || !/^[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*$/.test(data.language))
    error(file, "`language` must be a language code such as en, tw, gaa, ee or pcm.");
  if (data.topic !== undefined && !(Number.isInteger(data.topic) && data.topic > 0)) error(file, "`topic` must be the topic's issue number.");
}

function checkBody(file, dir, body) {
  const text = prose(body);
  if (/<\/?[A-Za-z][^>]*>/.test(text.replace(/<(?:https?:\/\/|mailto:)[^>]+>/g, "")))
    error(file, "Raw HTML isn't rendered on the blog. Write it in Markdown instead.");
  for (const [, src] of text.matchAll(/!\[[^\]]*\]\(\s*<?([^)\s>]+)/g)) {
    if (/^[a-z][a-z0-9+.-]*:/i.test(src) || src.startsWith("/") || src.split("/").includes(".."))
      error(file, `The image ${src} must be a file in this post's folder, linked as ./name.png.`);
    else if (!IMAGE.test(src)) error(file, `The image ${src} must be a PNG, JPEG, WebP or GIF.`);
    else if (!existsSync(path.join(dir, src))) error(file, `The image ${src} isn't in the post's folder.`);
  }
  if (/GHA-\d{9}-\d/.test(body)) warn(file, "This looks like a Ghana Card number. Make sure it's made up, not a real person's.");
  if (/(?:\+233|\b0)[25]\d{8}\b/.test(body)) warn(file, "This looks like a Ghanaian phone number. Make sure it's made up, not a real person's.");
}

const posts = existsSync(ROOT) ? readdirSync(ROOT, { withFileTypes: true }) : [];
for (const entry of posts) {
  const dir = path.join(ROOT, entry.name);
  const rel = path.relative(process.cwd(), dir);
  if (!entry.isDirectory()) {
    if (entry.name !== ".gitkeep") error(rel, "Put each post in its own folder under posts/.");
    continue;
  }
  if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(entry.name) || entry.name.length > 80)
    error(rel, "Name the post's folder with lowercase words and hyphens, such as deploy-laravel-with-postgres.");
  const index = path.join(dir, "index.md");
  if (!existsSync(index)) {
    error(rel, "Each post's folder needs an index.md.");
    continue;
  }
  const raw = readFileSync(index, "utf8");
  const m = /^---\n([\s\S]*?)\n---\n?/.exec(raw);
  if (!m) {
    error(path.relative(process.cwd(), index), "Start index.md with front matter between two --- lines, as in templates/post.md.");
    continue;
  }
  let data;
  try {
    data = parse(m[1]) ?? {};
  } catch (e) {
    error(path.relative(process.cwd(), index), `The front matter isn't valid YAML: ${e.message.split("\n")[0]}`);
    continue;
  }
  checkFrontMatter(path.relative(process.cwd(), index), data);
  checkBody(path.relative(process.cwd(), index), dir, raw.slice(m[0].length));

  let total = 0;
  for (const file of filesIn(dir)) {
    const size = statSync(file).size;
    const relFile = path.relative(process.cwd(), file);
    total += size;
    const inData = path.relative(dir, file).split(path.sep)[0] === "data";
    if (inData) {
      if (size > 5 * MB) error(relFile, "Data files must be 5 MB or smaller. Link to a larger dataset from the post instead.");
    } else if (IMAGE.test(file)) {
      if (size > MB) error(relFile, "Images must be 1 MB or smaller.");
    } else if (file !== index) {
      error(relFile, "Beside index.md a post's folder holds only images; put scripts and results in its data/ folder.");
    }
  }
  if (total > 20 * MB) error(rel, "A post's folder must be 20 MB or smaller in total.");
}

console.log(`Checked ${posts.filter((p) => p.isDirectory()).length} posts: ${errors} errors, ${warnings} warnings.`);
process.exit(errors ? 1 : 0);
