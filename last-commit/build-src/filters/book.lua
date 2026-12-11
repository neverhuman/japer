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
local FORMAT_HTML = FORMAT:match("html") ~= nil
local ROOT = "."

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

local function html_escape(s)
  return (s:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;"))
end

local function token_inline(tok)
  local inner = tok:sub(2, -2)
  if FORMAT_LATEX then
    return pandoc.RawInline("latex", "\\lctoken{" .. latex_escape(inner) .. "}")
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
    return pandoc.RawInline("latex", "\\lcdef{" .. latex_escape(term) .. "}")
  end
  return pandoc.RawInline("html", '<dfn id="def-' .. term:lower():gsub("[^%w]+", "-") .. '">' .. html_escape(term) .. "</dfn>")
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
      while j <= #inlines and j < i + 12 do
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
        out:insert(token_inline(found.tok))
        if #found.rest > 0 then out:insert(pandoc.Str(found.rest)) end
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
      for term in idx:gmatch("[^;]+") do
        out[#out + 1] = "\\index{" .. latex_escape(term:gsub("^%s+", ""):gsub("%s+$", "")) .. "}"
      end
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
      open = "\\begin{lcthesis}{" .. latex_escape(title) .. "}"
      close = "\\end{lcthesis}"
    else
      open = "\\begin{lcbox}{" .. spec.color .. "}{" .. latex_escape(title) .. "}"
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

local function CodeBlock(cb)
  if FORMAT_LATEX then
    return pandoc.RawBlock("latex",
      "\\begin{Verbatim}[fontsize=\\small,xleftmargin=1.2em,frame=leftline,framerule=0.6pt,rulecolor=\\color{gray2},framesep=0.8em]\n"
      .. cb.text .. "\n\\end{Verbatim}")
  end
  return nil
end

-- Chapters keep their book number in print; front-matter chapters are unnumbered.
local MAINMATTER = false
local function Header(h)
  if h.level ~= 1 then return nil end
  local n = h.identifier:match("^ch%-(%d+)$")
  local title = pandoc.utils.stringify(h.content)
  if FORMAT_LATEX then
    if n then
      local short = title:match("^([^:]+):") or title
      local ltx = pandoc.write(pandoc.Pandoc({ pandoc.Plain(h.content) }), "latex"):gsub("%s+$", "")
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
  if FORMAT_HTML and n then
    h.attributes["data-chapter"] = n
    return h
  end
  return nil
end

local function Meta(meta)
  if meta["lc-root"] then ROOT = pandoc.utils.stringify(meta["lc-root"]) end
  return nil
end

return {
  { Meta = Meta },
  { Inlines = Inlines, RawInline = RawInline, RawBlock = RawBlock },
  { BlockQuote = BlockQuote, Figure = Figure, Table = Table, CodeBlock = CodeBlock, Header = Header },
}
