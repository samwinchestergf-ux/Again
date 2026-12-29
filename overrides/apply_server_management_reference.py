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



# Replace the legacy empty-state card with the existing two-column server grid.
# Keep the server cards and the integrated Add Media Server card unchanged.
legacy_block = '''        if (servers.isEmpty()) {
            Card(colors = CardDefaults.cardColors(containerColor = surface), shape = RoundedCornerShape(18.dp)) {
                Column(Modifier.fillMaxWidth().padding(22.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    Icon(Icons.Default.Dns, null, tint = muted, modifier = Modifier.size(42.dp))
                    Spacer(Modifier.height(10.dp))
                    Text("Ainda não tens servidores", color = fg, fontWeight = FontWeight.SemiBold)
                    Text("Adiciona um Emby ou Jellyfin para testar a ligação e consultar a informação real do servidor.", color = muted)
                    Spacer(Modifier.height(14.dp))
                    Button(onClick = { editingServer = null; showProviderPicker = true }) { Text("Adicionar servidor") }
                }
            }
        } else {
            LazyVerticalGrid(
'''
replacement = '''        LazyVerticalGrid(
'''
if legacy_block not in s:
    raise SystemExit("Legacy empty-state block not found exactly; refusing to alter a different layout.")
s = s.replace(legacy_block, replacement, 1)

legacy_close = '''            }
        }
    }

    if (showProviderPicker) {'''
if legacy_close not in s:
    raise SystemExit("Legacy empty-state closing block not found; refusing an unsafe edit.")
s = s.replace(legacy_close, '''            }
    }

    if (showProviderPicker) {''', 1)

legacy_header = '            FilledTonalButton(onClick = { editingServer = null; showProviderPicker = true; error = null }) { Icon(Icons.Default.Add, null); Spacer(Modifier.width(6.dp)); Text("Adicionar") }'
if legacy_header not in s:
    raise SystemExit("Legacy duplicate header Add button not found.")
s = s.replace(legacy_header, "", 1)

if 'LazyVerticalGrid(' not in s or 'item(key = "add-server-card")' not in s:
    raise SystemExit("Two-column grid or integrated Add Media Server card is missing.")
if 'Ainda não tens servidores' in s or legacy_header in s:
    raise SystemExit("Legacy empty state or duplicate Add action remains.")
p.write_text(s, encoding="utf-8")
print("Applied isolated Add Media Server card change: legacy empty state removed; two-column grid and integrated Add card always visible.")

# Constrain the whole provider picker dialog, not only its inner content.
# Compose AlertDialog otherwise keeps its wider default window on phones.
picker_anchor = '''    if (showProviderPicker) {
        AlertDialog(
            onDismissRequest = { showProviderPicker = false },'''
picker_replacement = '''    if (showProviderPicker) {
        AlertDialog(
            modifier = Modifier.widthIn(max = 340.dp),
            onDismissRequest = { showProviderPicker = false },'''
if picker_anchor not in s:
    raise SystemExit("Provider picker AlertDialog anchor not found.")
s = s.replace(picker_anchor, picker_replacement, 1)
if 'modifier = Modifier.widthIn(max = 340.dp)' not in s:
    raise SystemExit("Provider picker dialog width constraint was not applied.")
p.write_text(s, encoding="utf-8")

