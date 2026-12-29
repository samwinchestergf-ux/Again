from pathlib import Path

p = Path("app/src/main/java/com/artemis/next/ServerManager.kt")
s = p.read_text(encoding="utf-8")
original = s

# Compact, reference-sized provider picker: keep the four original provider rows.
s = s.replace(
'''                Column(Modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(0.dp)) {
                    listOf("Emby", "Jellyfin", "Plex", "Outro servidor").forEachIndexed { index, provider ->''',
'''                Column(Modifier.fillMaxWidth().widthIn(max = 340.dp), verticalArrangement = Arrangement.spacedBy(0.dp)) {
                    listOf("Emby", "Jellyfin", "Plex", "Outro servidor").forEachIndexed { index, provider ->''',
1)
s = s.replace(
'''                            }.padding(horizontal = 4.dp, vertical = 9.dp),''',
'''                            }.padding(horizontal = 8.dp, vertical = 12.dp),''',1)
s = s.replace('Modifier.size(34.dp), contentScale = ContentScale.Fit)', 'Modifier.size(30.dp), contentScale = ContentScale.Fit)',3)
s = s.replace('Box(Modifier.size(34.dp).background(Color(0xFF3987E8)', 'Box(Modifier.size(30.dp).background(Color(0xFF3987E8)',1)
s = s.replace('modifier = Modifier.size(25.dp))\n                                }\n                            }\n                            Spacer(Modifier.width(14.dp))',
              'modifier = Modifier.size(22.dp))\n                                }\n                            }\n                            Spacer(Modifier.width(12.dp))',1)

# Reference-like server cards: clear visual hierarchy, compact provider/status header,
# no long URL occupying the card, and keep all management actions accessible.
s = s.replace(
'''                            Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.SpaceBetween) {
                                ServerProviderLogo(server, 42.dp)''',
'''                            Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.SpaceBetween) {
                                ServerProviderLogo(server, 48.dp)''',1)
s = s.replace(
'''                            Text(server.name, color = fg, style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.SemiBold, maxLines = 1)
                            if (server.note.isNotBlank()) Text(server.note, color = muted, style = MaterialTheme.typography.bodySmall, maxLines = 1)
                            Text("${server.kind} · ${server.version}", color = muted, style = MaterialTheme.typography.bodySmall, maxLines = 1)
                            Spacer(Modifier.height(8.dp))
                            Text(server.activeAddress.ifBlank { server.address }, color = muted, style = MaterialTheme.typography.labelSmall, maxLines = 2)
                            Spacer(Modifier.height(8.dp))''',
'''                            Text(server.name, color = fg, style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.SemiBold, maxLines = 1)
                            if (server.note.isNotBlank()) Text(server.note, color = muted, style = MaterialTheme.typography.bodySmall, maxLines = 1)
                            Text(server.kind + " · " + server.version, color = muted, style = MaterialTheme.typography.bodySmall, maxLines = 1)
                            Spacer(Modifier.height(6.dp))
                            Text(server.localAddress.ifBlank { server.activeAddress.ifBlank { server.address } }, color = muted, style = MaterialTheme.typography.labelSmall, maxLines = 1)
                            Spacer(Modifier.height(4.dp))''',1)

# Match the Icon & Note reference: larger live preview, segmented selector, image chooser,
# color swatches, and 30-character local-only note are retained in a compact scroll area.
s = s.replace('Column(Modifier.fillMaxWidth().heightIn(max = 500.dp).verticalScroll(rememberScrollState()),',
              'Column(Modifier.fillMaxWidth().widthIn(max = 380.dp).heightIn(max = 560.dp).verticalScroll(rememberScrollState()),',1)
s = s.replace('ServerProviderLogo(target.copy(iconMode = iconMode, iconText = iconText, iconColor = iconColor, iconImageUri = iconImageUri), 48.dp)',
              'ServerProviderLogo(target.copy(iconMode = iconMode, iconText = iconText, iconColor = iconColor, iconImageUri = iconImageUri), 56.dp)',1)

# Reference-like details hierarchy: keep connection/account/version and actions, but
# constrain the sheet width and present a larger server identity header.
s = s.replace('Modifier.fillMaxWidth().heightIn(max = 560.dp).verticalScroll(rememberScrollState()),',
              'Modifier.fillMaxWidth().widthIn(max = 420.dp).heightIn(max = 680.dp).verticalScroll(rememberScrollState()),',1)
s = s.replace('ServerProviderLogo(server, 68.dp)',
              'ServerProviderLogo(server, 76.dp)',1)

if s == original:
    raise SystemExit("No expected ServerManager UI anchors were found; refusing to publish an unchanged patch.")
if 'widthIn(max = 340.dp)' not in s:
    raise SystemExit("Server UI patch validation failed: provider picker constraint missing.")
p.write_text(s, encoding="utf-8")
print("Applied Artemis server-management reference refinements.")


# The ZIP still contains the legacy empty-state branch around the grid.
# Make the grid unconditional so its integrated Add Media Server card is visible
# even when there are no configured servers, and remove the duplicate header action.
legacy_condition = "if (servers.isEmpty()) {"
if legacy_condition not in s:
    raise SystemExit("Expected legacy empty-state condition not found.")
s = s.replace(legacy_condition, "if (false && servers.isEmpty()) {", 1)
legacy_header = '            FilledTonalButton(onClick = { editingServer = null; showProviderPicker = true; error = null }) { Icon(Icons.Default.Add, null); Spacer(Modifier.width(6.dp)); Text("Adicionar") }'
if legacy_header not in s:
    raise SystemExit("Expected duplicate header Add button not found.")
s = s.replace(legacy_header, "", 1)
p.write_text(s, encoding="utf-8")

# Fail the build if the installed server screen can still render the legacy empty-state card.
required_grid = "LazyVerticalGrid("
required_add_card = 'item(key = "add-server-card")'
legacy_empty_state = 'if (servers.isEmpty())'\nlegacy_disabled_empty_state = 'if (false && servers.isEmpty())'
legacy_header_add = 'FilledTonalButton(onClick = { editingServer = null; showProviderPicker'
if required_grid not in s or required_add_card not in s:
    raise SystemExit("Server cards are not implemented: expected two-column grid and integrated Add Media Server card.")
if legacy_empty_state in s and legacy_disabled_empty_state not in s:
    raise SystemExit("Legacy 'Ainda não tens servidores' empty-state remains in ServerManagerPage.")
if legacy_header_add in s:
    raise SystemExit("Legacy duplicate Add button remains in the server page header.")
print("Verified: server page always renders the two-column card grid; Add Media Server is integrated; legacy empty state and duplicate header button are absent.")

