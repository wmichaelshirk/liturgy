-- Fonts kept in the repository (common/fonts/) are taken from there, never
-- from a copy installed on the machine. The Makefile puts common/fonts/ on
-- OPENTYPEFONTS; this finds KJV1611 there and gives its folder to fontspec
-- as \KJVPath.
local path = kpse.find_file("KJV1611.otf", "opentype fonts")
if not path or not path:find("common/fonts/", 1, true) then
  tex.error("KJV1611.otf not found in common/fonts/ (build with make)")
else
  token.set_macro("KJVPath", path:match("^(.*/)"))
end
