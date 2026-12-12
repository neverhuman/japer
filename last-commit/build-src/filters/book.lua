-- The Last Commit: one filter for the print (LaTeX) and screen (HTML) editions.
--
-- Boxes: a blockquote whose first paragraph opens with a fixed bold label
--   (docs/04-format.md) becomes a styled box.
-- Tokens: [AUTHOR], [A-nn], [DECISION: D-nn], [E-n], [VERIFY] and the rest stay
--   visible and styled, so a reviewer cannot miss a gap.
-- Traces: hidden <!-- R-AD-18 --> comments are dropped from print. The screen
--   edition keeps them as small tags a reader can switch on.
-- Figures: "Figure N-K." opens every caption in bold; print uses the PDF twin of
--   each SVG; alt text comes from the alt attribute.
-- Chapters: "# Title {#ch-N}" keeps its book number in print.

local FORMAT_LATEX = FORMAT:match("latex") ~= nil
local FORMAT_HTML = (FORMAT:match("html") ~= nil) or (FORMAT:match("epub") ~= nil)
local ROOT = "."
local MODE = "review" -- "review" shows workflow tokens; "reader" omits build-pipeline tokens for clean reading.

local LABELS = {
  ["The Lab (constructed)."] = { kind = "lab", color = "accent" },
  ["Engine Room."] = { kind = "engine", color = "gray1" },
  ["Thesis."] = { kind = "thesis", color = "accent" },
  ["Questions to Ask."] = { kind = "questions", color = "gray1" },
  ["Run the Numbers."] = { kind = "numbers", color = "gray1" },
  ["Failure File."] = { kind = "failure", color = "gray1" },
  ["My Advice."] = { kind = "advice", color = "accent" },
  ["From the Floor."] = { kind = "floor", color = "gray1" },
  ["Asset Note."] = { kind = "asset", color = "gray1" },
  ["Try It."] = { kind = "tryit", color = "accent" },
}

local TOKEN_PATTERNS = {
  "^%[AUTHOR[^%]]*%]", "^%[A%-%d%d[^%]]*%]", "^%[DECISION: D%-%d%d%]", "^%[E%-%d+%a?%]",
  "^%[EXPERIMENT NOT RUN%]", "^%[INTERVIEW%]", "^%[SCENE NEEDED%]", "^%[COUNSEL%]", "^%[VERIFY%]",
}

local function latex_escape(s)
  return (s:gsub("\\", "\\textbackslash{}"):gsub("([#$%%&_{}])", "\\%1"):gsub("~", "\\textasciitilde{}"):gsub("%^", "\\textasciicircum{}"))
end

-- Index comments contain literal subjects. Clean boilerplate meta-entries,
-- normalize casing canonically so "Accountability" and "accountability" merge,
-- and quote makeindex's special characters before writing to the .idx file.
local INDEX_DROP = {
  ["additional resources"] = true, ["conclusion"] = true, ["half-life"] = true,
  ["open problems"] = true, ["where the human stays"] = true, ["try it"] = true,
  ["thesis"] = true, ["my advice"] = true, ["failure file"] = true,
  ["engine room"] = true, ["run the numbers"] = true, ["questions to ask"] = true,
  ["asset note"] = true, ["the lab"] = true, ["a-17"] = true,
}

local PROPER_TERMS = {
  ["admiralty"] = "Admiralty", ["jankurai"] = "Jankurai", ["jeryu"] = "Jeryu",
  ["micron"] = "Micron", ["dope"] = "DOPE", ["git"] = "Git", ["github"] = "GitHub",
  ["jujutsu"] = "Jujutsu", ["gitbutler"] = "GitButler", ["sapling"] = "Sapling",
  ["mcp"] = "MCP", ["tost"] = "TOST", ["metr"] = "METR", ["dora"] = "DORA",
  ["soc 2"] = "SOC 2", ["sqlite"] = "SQLite", ["python"] = "Python", ["rust"] = "Rust",
  ["typescript"] = "TypeScript", ["yaml"] = "YAML", ["json"] = "JSON", ["csv"] = "CSV",
  ["utc"] = "UTC", ["ci"] = "CI", ["api"] = "API", ["hmac"] = "HMAC", ["sha-256"] = "SHA-256",
  ["w-17"] = "W-17", ["dynamic ip"] = "Dynamic IP", ["static ip"] = "Static IP",
  ["brooks's law"] = "Brooks's law", ["amdahl's law"] = "Amdahl's law",
  ["goodhart's law"] = "Goodhart's law", ["conway's law"] = "Conway's law",
  ["karpathy"] = "Karpathy, Andrej", ["langchain"] = "LangChain",
  ["baitbench"] = "BaitBench", ["coral"] = "CORAL", ["terminal bench 2.0"] = "Terminal Bench 2.0",
  ["mcnemar test"] = "McNemar test", ["mcnemar"] = "McNemar test", ["openhands"] = "OpenHands",
  ["gap ledger"] = "Gap Ledger", ["swe-bench"] = "SWE-bench", ["kdp"] = "KDP",
  ["gvisor"] = "gVisor", ["firecracker"] = "Firecracker", ["claude code"] = "Claude Code",
  ["codex"] = "Codex", ["docker"] = "Docker", ["linux"] = "Linux",
}

local function normalize_index_term(raw)
  local s = raw:gsub("^%s+", ""):gsub("%s+$", ""):gsub("%s+", " ")
  if s == "" then return nil end
  local lo = s:lower()
  if INDEX_DROP[lo] then return nil end
  if PROPER_TERMS[lo] then return PROPER_TERMS[lo] end
  -- Keep explicit IDs (GAP-01, T-04, B-02, E-3, PL001, PB001, HLT-001, F1, I4),
  -- camelCase proper nouns (OpenHands, McNemar, GitButler), and "Surname, First" entries as-is.
  if s:match("^[A-Z][A-Z0-9]*%-%d") or s:match("^P[LB]%d%d%d") or s:match("^[FI]%d%d?$")
     or s:match("^[A-Z][a-z]+[A-Z]") or s:match(",%s+[A-Z]") then
    return s
  end
  -- Lowercase ordinary noun phrases whose first word is capitalized only by sentence position,
  -- while preserving acronyms inside (e.g., "CI gate", "API contract").
  if s:match("^[A-Z][a-z]") then
    return s:sub(1, 1):lower() .. s:sub(2)
  end
  return s
end

local function index_term(s)
  return latex_escape(s):gsub('(["!@|])', '"%1')
end

local function html_escape(s)
  return (s:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;"))
end

-- A token prints as it was typed. The reader's smart extension has already curled its quotes and joined its
-- dots and dashes, so they go back to the source's ASCII here, and LaTeX prints them straight (the token font's
-- TeX ligatures would curl a plain ' again). The mark on the page is then the mark in the source, which
-- tools/check_rendered.py compares token for token.
local function as_typed(s)
  return (s:gsub("\u{2019}", "'"):gsub("\u{2018}", "'"):gsub("\u{201C}", '"'):gsub("\u{201D}", '"')
           :gsub("\u{2026}", "..."):gsub("\u{2014}", "---"):gsub("\u{2013}", "--"))
end

local function token_inline(tok)
  local inner = as_typed(tok:sub(2, -2))
  if FORMAT_LATEX then
    local tex = latex_escape(inner):gsub("'", "\\textquotesingle{}"):gsub('"', "\\textquotedbl{}"):gsub("%-%-%-", "-{}-{}-"):gsub("%-%-", "-{}-")
    return pandoc.RawInline("latex", "\\lctoken{" .. tex .. "}")
  end
  return pandoc.RawInline("html", '<span class="token" title="Open item for the author or a later wave">[' .. html_escape(inner) .. "]</span>")
end

local function match_token(s)
  for _, p in ipairs(TOKEN_PATTERNS) do
    local m = s:match(p)
    if m then return m end
  end
  return nil
end

-- Join a run of Str/Space starting at i and look for a token at its start.
local function def_inline(emph)
  local term = pandoc.utils.stringify(emph)
  if FORMAT_LATEX then
    local norm = normalize_index_term(term)
    if norm then
      return pandoc.RawInline("latex", "\\emph{" .. latex_escape(term) .. "}\\index{" .. index_term(norm) .. "}")
    end
    return pandoc.RawInline("latex", "\\emph{" .. latex_escape(term) .. "}")
  end
  return pandoc.RawInline("html", '<dfn id="def-' .. term:lower():gsub("[^%w]+", "-") .. '">' .. html_escape(term) .. "</dfn>")
end

local READER_STRIP_PATTERNS = {
  "^%[DECISION: D%-%d%d%]$",
  "^%[A%-%d%d[^%]]*%]$",
  "^%[AUTHOR: approve%]$",
  "^%[VERIFY%]$",
  "^%[E%-%d+%a?%]$",
  "^%[COUNSEL%]$",
  "^%[EXPERIMENT NOT RUN%]$",
  "^%[SCENE NEEDED%]$",
  "^%[INTERVIEW%]$",
}

local function should_strip_in_reader(tok)
  for _, p in ipairs(READER_STRIP_PATTERNS) do
    if tok:match(p) then return true end
  end
  return false
end

local function Inlines(inlines)
  local out = pandoc.List()
  local i = 1
  while i <= #inlines do
    local el = inlines[i]
    local nxt = inlines[i + 1]
    if el.t == "Emph" and nxt and nxt.t == "Str" and nxt.text:sub(1, 6) == "{.def}" then
      -- Glossary mark: *term*{.def} (docs/04-format.md, "Index and glossary tags").
      out:insert(def_inline(el))
      local rest = nxt.text:sub(7)
      if #rest > 0 then out:insert(pandoc.Str(rest)) end
      i = i + 2
    elseif el.t == "Str" and el.text:sub(1, 1) == "[" then
      local buf, j, found = "", i, nil
      -- Up to 40 inlines, about 20 words: an AUTHOR token may carry a short question
      -- ("[AUTHOR: was it ever presented as acceptance]" is 13). The run still stops at
      -- the first ']' and at any element that is not a word or a space.
      while j <= #inlines and j < i + 40 do
        local e = inlines[j]
        if e.t == "Str" then buf = buf .. e.text
        elseif e.t == "Space" then buf = buf .. " "
        else break end
        local tok = match_token(buf)
        if tok then
          found = { tok = tok, j = j, rest = buf:sub(#tok + 1) }
          break
        end
        if e.t == "Str" and e.text:find("%]") then break end
        j = j + 1
      end
      if found then
        if MODE == "reader" and should_strip_in_reader(found.tok) then
          -- Avoid dangling space before punctuation or double spaces when stripping workflow tokens
          if #out > 0 and out[#out].t == "Space" then
            if #found.rest > 0 and found.rest:match("^[%.,;:%?!%)%]]") then
              out:remove(#out)
            elseif found.j + 1 <= #inlines and inlines[found.j + 1].t == "Space" then
              out:remove(#out)
            elseif found.j + 1 > #inlines then
              out:remove(#out)
            end
          end
          if #found.rest > 0 then out:insert(pandoc.Str(found.rest)) end
        else
          out:insert(token_inline(found.tok))
          if #found.rest > 0 then out:insert(pandoc.Str(found.rest)) end
        end
        i = found.j + 1
      else
        out:insert(el)
        i = i + 1
      end
    else
      out:insert(el)
      i = i + 1
    end
  end
  return out
end

-- Hidden traces and index tags.
local SPECIAL = { spine = true, lab = true, illustrative = true }

local function is_trace_list(body)
  local n = 0
  for tok in body:gmatch("[^%s,]+") do
    if not (SPECIAL[tok] or tok:match("^%u[%u%d%-]*%d%l?$")) then return false end
    n = n + 1
  end
  return n > 0
end

local function RawInline(el)
  if el.format ~= "html" then return nil end
  local body = el.text:match("^<!%-%-%s*(.-)%s*%-%->$")
  if not body then return nil end
  -- Any case: "Index:" is an index tag too, never a trace.
  local idx = body:lower():match("^index:") and body:match("^[^:]*:%s*(.+)$") or nil
  if idx then
    if FORMAT_LATEX then
      local out = {}
      for chunk in idx:gmatch("[^;]+") do
        local _, ncommas = chunk:gsub(",", "")
        if ncommas >= 2 then
          for term in chunk:gmatch("[^,]+") do
            local norm = normalize_index_term(term)
            if norm then out[#out + 1] = "\\index{" .. index_term(norm) .. "}" end
          end
        else
          local norm = normalize_index_term(chunk)
          if norm then out[#out + 1] = "\\index{" .. index_term(norm) .. "}" end
        end
      end
      if #out == 0 then return {} end
      return pandoc.RawInline("latex", table.concat(out))
    end
    return {}
  end
  -- The screen edition shows a comment only if it is a trace list: IDs and the special
  -- traces "spine", "lab" and "illustrative". Any other comment is an editor's note and is dropped.
  if FORMAT_HTML and is_trace_list(body) then
    return pandoc.RawInline("html", '<span class="trace">' .. html_escape(body) .. "</span>")
  end
  return {}
end

local function RawBlock(el)
  if el.format == "html" and el.text:match("^<!%-%-") then
    return {}
  end
  return nil
end

-- Boxes.
local function BlockQuote(el)
  local first = el.content[1]
  if not first or first.t ~= "Para" or not first.content[1] or first.content[1].t ~= "Strong" then
    return nil
  end
  local label = pandoc.utils.stringify(first.content[1])
  local spec = LABELS[label]
  if not spec then return nil end
  local title = label:gsub("%.$", "")
  local rest = pandoc.List(first.content)
  rest:remove(1)
  while #rest > 0 and (rest[1].t == "Space" or rest[1].t == "SoftBreak") do rest:remove(1) end
  local blocks = pandoc.List()
  if #rest > 0 then blocks:insert(pandoc.Para(rest)) end
  for k = 2, #el.content do blocks:insert(el.content[k]) end
  if FORMAT_LATEX then
    local open, close
    if spec.kind == "thesis" then
      open = "\\needspace{7\\baselineskip}\\begin{lcthesis}{" .. latex_escape(title) .. "}"
      close = "\\end{lcthesis}"
    else
      open = "\\needspace{7\\baselineskip}\\begin{lcbox}{" .. spec.color .. "}{" .. latex_escape(title) .. "}"
      close = "\\end{lcbox}"
    end
    local out = pandoc.List({ pandoc.RawBlock("latex", open) })
    out:extend(blocks)
    out:insert(pandoc.RawBlock("latex", close))
    return out
  end
  local head = pandoc.RawBlock("html", '<p class="box-label">' .. html_escape(title) .. "</p>")
  local inner = pandoc.List({ head })
  inner:extend(blocks)
  return pandoc.Div(inner, pandoc.Attr("", { "box", "box-" .. spec.kind }, { { "role", "note" } }))
end

-- "Figure N-K." and "Table N-K." in bold.
local function bold_label(inlines, word)
  if #inlines >= 3 and inlines[1].t == "Str" and inlines[1].text == word and inlines[2].t == "Space"
      and inlines[3].t == "Str" and inlines[3].text:match("^%d+%-%d+%.$") then
    local lab = pandoc.Strong({ inlines[1], inlines[2], inlines[3] })
    local out = pandoc.List({ lab })
    for k = 4, #inlines do out:insert(inlines[k]) end
    return out
  end
  return inlines
end

-- These portrait exhibits need space for two caption lines at the ordinary trim.
local tall_two_line_figures = {
  ["fig-5-4"] = true, ["fig-6-3"] = true, ["fig-6-4"] = true, ["fig-7-2"] = true,
}

-- Reserve caption space for tall exhibits identified in the full ordinary proof.
local tall_multi_line_portraits = {
  ["fig-6-6"] = true, ["fig-12-4"] = true, ["fig-16-3"] = true,
}

local full_book_portraits = {
  ["fig-8-4"] = true, ["fig-8-7"] = true, ["fig-12-5"] = true, ["fig-13-5"] = true,
  ["fig-13-6"] = true, ["fig-14-3"] = true, ["fig-16-2"] = true,
  ["fig-17-3"] = true, ["fig-17-4"] = true, ["fig-17-5"] = true, ["fig-18-2"] = true,
  ["fig-18-6"] = true, ["fig-20-5"] = true, ["fig-20-6"] = true, ["fig-21-3"] = true,
}

local function Figure(fig)
  local caption_blocks = fig.caption.long
  if caption_blocks and #caption_blocks > 0 and caption_blocks[1].content then
    caption_blocks[1].content = bold_label(caption_blocks[1].content, "Figure")
    fig.caption.long = caption_blocks
  end
  fig = fig:walk({
    Image = function(img)
      local alt = img.attributes["alt"]
      if alt then
        img.caption = pandoc.Inlines({ pandoc.Str(alt) })
        img.attributes["alt"] = nil
      end
      if FORMAT_LATEX then
        local src = img.src:gsub("%.svg$", ".pdf")
        if src:sub(1, 1) ~= "/" then src = ROOT .. "/" .. src:gsub("^%.%./", "") end
        img.src = src
      end
      return img
    end,
  })
  if FORMAT_LATEX and tall_multi_line_portraits[fig.identifier] then
    fig.content[1].content:insert(1, pandoc.RawInline("latex", "\\lcreservefigurecaption{64pt}"))
  elseif FORMAT_LATEX and full_book_portraits[fig.identifier] then
    fig.content[1].content:insert(1, pandoc.RawInline("latex", "\\lcreservefigurecaption{44pt}"))
  elseif FORMAT_LATEX and tall_two_line_figures[fig.identifier] then
    fig.content[1].content:insert(1, pandoc.RawInline("latex", "\\lcreservefigurecaption{31pt}"))
  end
  -- This diagnosis grid must follow its callout and avoid stacking above the thesis box.
  if FORMAT_LATEX and fig.identifier == "fig-4-3" then
    return {pandoc.RawBlock("latex", "\\begingroup\\floatplacement{figure}{H}"),
            fig, pandoc.RawBlock("latex", "\\endgroup")}
  end
  return fig
end

local function Table(tbl)
  local cap = tbl.caption.long
  if cap and #cap > 0 and cap[1].content then
    cap[1].content = bold_label(cap[1].content, "Table")
    tbl.caption.long = cap
  end
  if FORMAT_HTML then
    return pandoc.Div({ tbl }, pandoc.Attr("", { "table-wrap" }))
  end
  return tbl
end

local function Code(el)
  if not FORMAT_LATEX then return nil end
  if not (el.text:find("/") or el.text:find("_") or el.text:find("%+")) then return nil end
  local esc = latex_escape(el.text)
    :gsub("://", "\1")
    :gsub("/", "/\\allowbreak{}")
    :gsub("\1", "://\\allowbreak{}")
    :gsub("\\_", "\\_\\allowbreak{}")
    :gsub("%+", "+\\allowbreak{}")
  return pandoc.RawInline("latex", "\\texttt{" .. esc .. "}")
end

local function CodeBlock(cb)
  local cap = cb.attributes["caption"]
  local id = cb.identifier or ""
  if FORMAT_LATEX then
    local _, nl = cb.text:gsub("\n", "\n")
    local lines = nl + 1
    local opts = lines > 14 and "[breakable]" or ""
    local header = ""
    if cap and #cap > 0 then
      local lbl = (#id > 0) and ("\\phantomsection\\label{" .. id .. "}") or ""
      header = lbl .. "{\\sffamily\\bfseries\\footnotesize\\color{ink}" .. latex_escape(cap) .. "}\\par\\vspace{0.35em}\n"
    end
    return pandoc.RawBlock("latex",
      "\\begin{lccodebox}" .. opts .. "\n"
      .. header
      .. "\\begin{Verbatim}[fontsize=\\fontsize{9.2}{11.2}\\selectfont,breaklines=true,breakanywhere=true,breakafter=/,breaksymbolleft={},breaksymbolright={},breakanywheresymbolpre={},breakanywheresymbolpost={},breakbeforesymbolpre={},breakbeforesymbolpost={},breakaftersymbolpre={},breakaftersymbolpost={}]\n"
      .. cb.text .. "\n\\end{Verbatim}\n\\end{lccodebox}")
  end
  if FORMAT_HTML and cap and #cap > 0 then
    local id_attr = (#id > 0) and (' id="' .. html_escape(id) .. '"') or ""
    return pandoc.RawBlock("html",
      '<figure class="listing"' .. id_attr .. '><figcaption><strong>' .. html_escape(cap)
      .. '</strong></figcaption><pre><code>' .. html_escape(cb.text) .. '</code></pre></figure>')
  end
  return nil
end

-- Chapters keep their book number in print; part dividers and front-matter chapters are unnumbered.
local MAINMATTER = false
local function Header(h)
  if h.level ~= 1 then return nil end
  local part_num = h.identifier:match("^part%-(%d+)$")
  local n = h.identifier:match("^ch%-(%d+)$")
  local title = pandoc.utils.stringify(h.content)
  if FORMAT_LATEX then
    if part_num then
      local label, rest = title:match("^(Part%s+[IVX]+):%s*(.+)$")
      label = label or ("Part " .. part_num)
      rest = rest or title
      local pre = ""
      if not MAINMATTER then
        pre = "\\mainmatter\n"
        MAINMATTER = true
      end
      return pandoc.RawBlock("latex", pre
        .. "\\lcpartpage{" .. latex_escape(label) .. "}{" .. latex_escape(rest) .. "}\\label{" .. h.identifier .. "}")
    end
    if n then
      local short = title:match("^([^:]+):") or title
      local ltx = pandoc.write(pandoc.Pandoc({ pandoc.Plain(h.content) }), "latex"):gsub("%s+$", ""):gsub("%-%-", "–")
      local pre = ""
      if not MAINMATTER then
        pre = "\\mainmatter\n"
        MAINMATTER = true
      end
      return pandoc.RawBlock("latex", pre
        .. "\\setcounter{chapter}{" .. (tonumber(n) - 1) .. "}\\setcounter{footnote}{0}\n"
        .. "\\chapter[" .. ltx .. "][" .. latex_escape(short) .. "]{" .. ltx .. "}\\label{" .. h.identifier .. "}")
    end
    return pandoc.RawBlock("latex",
      "\\chapter*{" .. latex_escape(title) .. "}\\addcontentsline{toc}{chapter}{" .. latex_escape(title) .. "}"
      .. "\\markboth{" .. latex_escape(title) .. "}{" .. latex_escape(title) .. "}")
  end
  if FORMAT_HTML and part_num then
    h.classes:insert("part-title")
    return h
  end
  if FORMAT_HTML and n then
    h.attributes["data-chapter"] = n
    return h
  end
  return nil
end

local function Meta(meta)
  if meta["lc-root"] then ROOT = pandoc.utils.stringify(meta["lc-root"]) end
  if meta["lc-mode"] then MODE = pandoc.utils.stringify(meta["lc-mode"]) end
  return nil
end

-- Inlines runs in a pass of its own, before RawInline and RawBlock, so it sees every comment still in place:
-- the token loop stops at any element that is not a word or a space, so a comment of any kind (a trace, an
-- index tag or an editor's note) ends an author token on screen and in print alike, as words() counts it.
return {
  { Meta = Meta },
  { Inlines = Inlines },
  { RawInline = RawInline, RawBlock = RawBlock },
  { BlockQuote = BlockQuote, Figure = Figure, Table = Table, Code = Code, CodeBlock = CodeBlock, Header = Header },
}
