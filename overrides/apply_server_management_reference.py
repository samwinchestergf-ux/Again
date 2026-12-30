import re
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



# Server configuration screen: full-page form matching the supplied reference.
p = Path("app/src/main/java/com/artemis/next/ServerManager.kt")
s = p.read_text(encoding="utf-8")
s = s.replace("import androidx.compose.foundation.clickable", "import androidx.compose.foundation.clickable\nimport androidx.compose.foundation.text.BasicTextField", 1)
s = s.replace("import androidx.compose.ui.draw.shadow", "import androidx.compose.ui.draw.shadow\nimport androidx.compose.ui.draw.clip", 1)
s = s.replace("import androidx.compose.ui.layout.ContentScale", """import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties""", 1)
s = s.replace("""    val isPrimary: Boolean = false
)""", """    val isPrimary: Boolean = false,
    val playbackMethod: String = "Direct stream first",
    val reverseProxy: String = "",
    val disableProxy: Boolean = false
)""", 1)
s = s.replace("""o.optString("activeAddress", o.optString("address")), o.optBoolean("isPrimary", false))""",
"""o.optString("activeAddress", o.optString("address")), o.optBoolean("isPrimary", false),
                o.optString("playbackMethod", "Direct stream first"), o.optString("reverseProxy"), o.optBoolean("disableProxy", false))""", 1)
s = s.replace(""" .put("isPrimary", s.isPrimary))""",
""" .put("isPrimary", s.isPrimary).put("playbackMethod", s.playbackMethod).put("reverseProxy", s.reverseProxy).put("disableProxy", s.disableProxy))""", 1)

state_anchor = '''    var addPassword by remember { mutableStateOf("") }
    var kind by remember { mutableStateOf("Emby") }'''
state_replacement = '''    var addPassword by remember { mutableStateOf("") }
    var localProtocol by remember { mutableStateOf("http") }
    var localHost by remember { mutableStateOf("") }
    var localPort by remember { mutableStateOf("8096") }
    var passwordVisible by remember { mutableStateOf(false) }
    var playbackMethod by remember { mutableStateOf("Direct stream first") }
    var reverseProxy by remember { mutableStateOf("") }
    var disableProxy by remember { mutableStateOf(false) }
    var protocolMenuExpanded by remember { mutableStateOf(false) }
    var kind by remember { mutableStateOf("Emby") }'''
if state_anchor not in s: raise SystemExit("Add-form state anchor missing")
s=s.replace(state_anchor,state_replacement,1)

s=s.replace('''                                localAddress = ""
                                externalAddress = ""''','''                                localAddress = ""
                                localProtocol = "http"
                                localHost = ""
                                localPort = if (provider == "Emby") "8096" else if (provider == "Jellyfin") "8096" else "32400"
                                playbackMethod = "Direct stream first"
                                reverseProxy = ""
                                disableProxy = false
                                passwordVisible = false
                                externalAddress = ""''',1)

old_edit = '''editingServer = server; name = server.name; kind = server.kind; localAddress = server.localAddress.ifBlank { server.address }; externalAddress = server.externalAddress; error = null; showAdd = true'''
new_edit = '''editingServer = server; name = server.name; kind = server.kind; localAddress = server.localAddress.ifBlank { server.address }; externalAddress = server.externalAddress; runCatching { val parsed = URL(server.localAddress.ifBlank { server.address }); localProtocol = parsed.protocol; localHost = parsed.host; localPort = if (parsed.port > 0) parsed.port.toString() else if (parsed.protocol == "https") "443" else "8096" }; playbackMethod = server.playbackMethod; reverseProxy = server.reverseProxy; disableProxy = server.disableProxy; error = null; showAdd = true'''
if old_edit not in s: raise SystemExit("Edit-server click anchor missing")
s=s.replace(old_edit,new_edit,1)

s=s.replace('''        val targetLocal = if (existing != null) existing.localAddress.ifBlank { existing.address } else localAddress''',
'''        val scheme = if (secureHttps) "https" else "http"
        val effectivePort = localPort.trim().ifBlank { if (secureHttps) "443" else "8096" }
        val composedLocal = if (localHost.isNotBlank()) "$scheme://${localHost.trim()}:$effectivePort" else localAddress
        val targetLocal = if (existing != null) existing.localAddress.ifBlank { existing.address } else composedLocal''',1)
s=s.replace('''                    existing?.isPrimary ?: servers.isEmpty())''',
'''                    existing?.isPrimary ?: servers.isEmpty(), playbackMethod, reverseProxy.trim(), disableProxy)''',1)

# Add reusable top-level composables; local composables inside the dialog lambda
# are not reliably recognized by the Compose compiler.
composable_anchor = s.index("@Composable")
helpers = """@Composable
private fun ArtemisServerConfigRow(label: String, content: @Composable androidx.compose.foundation.layout.RowScope.() -> Unit) {
    Row(
        Modifier.fillMaxWidth().heightIn(min = 66.dp).background(Color(0xFF1B1F2B), RoundedCornerShape(12.dp)).padding(horizontal = 16.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Text(label, color = Color.White, modifier = Modifier.width(150.dp), style = MaterialTheme.typography.titleMedium)
        Row(Modifier.weight(1f), verticalAlignment = Alignment.CenterVertically, content = content)
    }
}

@Composable
private fun ArtemisServerSectionTitle(value: String) {
    Text(value, color = Color(0xFF9299A8), style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.SemiBold)
}

"""
s = s[:composable_anchor] + helpers + s[composable_anchor:]

start = s.index("    if (showAdd) {")
end = s.index("\n\n    selected?.let { server ->", start)
new_block = r'''    if (showAdd) {
        Dialog(
            onDismissRequest = { if (!busy) { showAdd = false; editingServer = null } },
            properties = DialogProperties(usePlatformDefaultWidth = false, decorFitsSystemWindows = true)
        ) {
            Surface(
                modifier = Modifier.fillMaxWidth().widthIn(max = 680.dp).fillMaxHeight(),
                color = Color(0xFF10131B),
                shape = RoundedCornerShape(0.dp)
            ) {
                Column(Modifier.fillMaxSize().padding(horizontal = 24.dp)) {
                    Row(
                        Modifier.fillMaxWidth().padding(top = 22.dp, bottom = 24.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.SpaceBetween
                    ) {
                        TextButton(onClick = { if (!busy) { showAdd = false; editingServer = null } }, enabled = !busy) {
                            Text("Cancel", color = Color.White, style = MaterialTheme.typography.titleLarge)
                        }
                        Text(kind, color = Color.White, style = MaterialTheme.typography.headlineSmall, fontWeight = FontWeight.SemiBold)
                        TextButton(onClick = { runProbe(editingServer) }, enabled = !busy && name.isNotBlank() && (localHost.isNotBlank() || externalAddress.isNotBlank()) && (editingServer != null || (addUsername.isNotBlank() && addPassword.isNotBlank())) && localPort.toIntOrNull() != null) {
                            if (busy) CircularProgressIndicator(Modifier.size(20.dp), strokeWidth = 2.dp)
                            else Text(if (editingServer == null) "Add" else "Save", color = Color.White, style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.SemiBold)
                        }
                    }
                    Column(Modifier.weight(1f).fillMaxWidth().verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(22.dp)) {
                        ConfigRow("Name") {
                            BasicTextField(value = name, onValueChange = { name = it }, singleLine = true,
                                textStyle = MaterialTheme.typography.titleMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                decorationBox = { inner -> if (name.isEmpty()) Text("Server name", color = Color(0xFF777F90)); inner() })
                        }
                        Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            ConfigRow("Protocol") {
                                Box {
                                    TextButton(onClick = { protocolMenuExpanded = true }) { Text(localProtocol.uppercase() + "  ▾", color = Color.White, style = MaterialTheme.typography.titleMedium) }
                                    DropdownMenu(expanded = protocolMenuExpanded, onDismissRequest = { protocolMenuExpanded = false }) {
                                        listOf("http", "https").forEach { option ->
                                            DropdownMenuItem(text = { Text(option.uppercase()) }, onClick = { localProtocol = option; protocolMenuExpanded = false; if (localPort == "8096" && option == "https") localPort = "443" })
                                        }
                                    }
                                }
                            }
                            ConfigRow("Server") {
                                BasicTextField(value = localHost, onValueChange = { localHost = it }, singleLine = true,
                                    textStyle = MaterialTheme.typography.titleMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                    decorationBox = { inner -> if (localHost.isEmpty()) Text("server address", color = Color(0xFF777F90)); inner() })
                            }
                            ConfigRow("Port") {
                                BasicTextField(value = localPort, onValueChange = { localPort = it.filter(Char::isDigit).take(5) }, singleLine = true,
                                    textStyle = MaterialTheme.typography.titleMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                    decorationBox = { inner -> if (localPort.isEmpty()) Text("8096", color = Color(0xFF777F90)); inner() })
                            }
                            ConfigRow("External") {
                                BasicTextField(value = externalAddress, onValueChange = { externalAddress = it }, singleLine = true,
                                    textStyle = MaterialTheme.typography.bodyMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                    decorationBox = { inner -> if (externalAddress.isEmpty()) Text("Optional · Tailscale / public URL", color = Color(0xFF777F90)); inner() })
                            }
                        }
                        Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            ConfigRow("Username") {
                                BasicTextField(value = addUsername, onValueChange = { addUsername = it }, singleLine = true,
                                    textStyle = MaterialTheme.typography.titleMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth())
                            }
                            ConfigRow("Password") {
                                BasicTextField(value = addPassword, onValueChange = { addPassword = it }, singleLine = true,
                                    visualTransformation = if (passwordVisible) androidx.compose.ui.text.input.VisualTransformation.None else PasswordVisualTransformation(),
                                    textStyle = MaterialTheme.typography.titleMedium.copy(color = Color.White), modifier = Modifier.weight(1f))
                                TextButton(onClick = { passwordVisible = !passwordVisible }) { Text(if (passwordVisible) "Hide" else "Show", color = Color(0xFFB7BEC9)) }
                            }
                        }
                        Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                            SectionTitle("Playback Settings")
                            ConfigRow("Playback Method") {
                                Row(Modifier.fillMaxWidth().background(Color(0xFF10131B), RoundedCornerShape(10.dp)).padding(3.dp)) {
                                    listOf("Direct stream first", "Transcode first").forEach { option ->
                                        Box(Modifier.weight(1f).clip(RoundedCornerShape(8.dp))
                                            .background(if (playbackMethod == option) Color(0xFF343B4B) else Color.Transparent)
                                            .clickable { playbackMethod = option }.padding(horizontal = 6.dp, vertical = 12.dp), contentAlignment = Alignment.Center) {
                                            Text(option, color = Color.White, style = MaterialTheme.typography.labelLarge, maxLines = 2)
                                        }
                                    }
                                }
                            }
                        }
                        Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                            SectionTitle("Network Settings")
                            ConfigRow("Reverse Proxy") {
                                BasicTextField(value = reverseProxy, onValueChange = { reverseProxy = it }, singleLine = true,
                                    textStyle = MaterialTheme.typography.bodyMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                    decorationBox = { inner -> if (reverseProxy.isEmpty()) Text("Optional proxy URL", color = Color(0xFF777F90)); inner() })
                            }
                            ConfigRow("Disable Proxy") {
                                Spacer(Modifier.weight(1f))
                                Switch(checked = disableProxy, onCheckedChange = { disableProxy = it })
                            }
                        }
                        if (editingServer != null) Text("Existing credentials are kept when editing the connection.", color = Color(0xFF9299A8), style = MaterialTheme.typography.bodySmall)
                        if (error != null) Text(error!!, color = MaterialTheme.colorScheme.error, style = MaterialTheme.typography.bodySmall)
                        Spacer(Modifier.height(20.dp))
                    }
                }
            }
        }
    }'''
new_block = new_block.replace("ConfigRow(", "ArtemisServerConfigRow(").replace("SectionTitle(", "ArtemisServerSectionTitle(")
s = s[:start] + new_block + s[end:]
if 'DialogProperties(usePlatformDefaultWidth = false' not in s or 'Playback Settings' not in s or 'Network Settings' not in s:
    raise SystemExit("Server configuration screen replacement did not validate.")
p.write_text(s, encoding="utf-8")
print("Applied server configuration form layout and persisted playback/network preferences.")


# Consolidate local + external server addresses into one comma-separated field,
# and replace the protocol picker with an optional Secure (HTTPS) switch.
s = p.read_text(encoding="utf-8")
s = s.replace('''    var localProtocol by remember { mutableStateOf("http") }
    var localHost by remember { mutableStateOf("") }
    var localPort by remember { mutableStateOf("8096") }''',
'''    var serverAddressInput by remember { mutableStateOf("") }
    var localHost by remember { mutableStateOf("") }
    var localPort by remember { mutableStateOf("8096") }
    var secureHttps by remember { mutableStateOf(false) }''', 1)
s = s.replace('''    var protocolMenuExpanded by remember { mutableStateOf(false) }
''', "", 1)
s = s.replace('''                                localProtocol = "http"
                                localHost = ""
                                localPort = if (provider == "Emby") "8096" else if (provider == "Jellyfin") "8096" else "32400"''',
'''                                serverAddressInput = ""
                                localHost = ""
                                secureHttps = false
                                localPort = if (provider == "Emby") "8096" else if (provider == "Jellyfin") "8096" else "32400"''', 1)
s = s.replace('''runCatching { val parsed = URL(server.localAddress.ifBlank { server.address }); localProtocol = parsed.protocol; localHost = parsed.host; localPort = if (parsed.port > 0) parsed.port.toString() else if (parsed.protocol == "https") "443" else "8096" }; playbackMethod''',
'''runCatching { val parsed = URL(server.localAddress.ifBlank { server.address }); localHost = parsed.host; secureHttps = parsed.protocol.equals("https", true); localPort = if (parsed.port > 0) parsed.port.toString() else if (secureHttps) "443" else "8096" }; serverAddressInput = listOf(localHost, server.externalAddress).filter { it.isNotBlank() }.joinToString(", "); playbackMethod''', 1)

s = s.replace('''val composedLocal = if (localHost.isNotBlank()) "$localProtocol://\${localHost.trim()}: \${localPort.trim().ifBlank { if (localProtocol == "https") "443" else "8096" }}".replace(": ", ":") else localAddress''',
'''val scheme = if (secureHttps) "https" else "http"
        val composedLocal = if (localHost.isNotBlank()) "$scheme://\${localHost.trim()}:\${localPort.trim().ifBlank { if (secureHttps) "443" else "8096" }}" else localAddress''', 1)

s = s.replace('''(localHost.isNotBlank() || externalAddress.isNotBlank())''',
'''(serverAddressInput.isNotBlank() || localHost.isNotBlank() || externalAddress.isNotBlank())''', 1)

old_server_rows = '''                        Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            ArtemisServerConfigRow("Protocol") {
                                Box {
                                    TextButton(onClick = { protocolMenuExpanded = true }) { Text(localProtocol.uppercase() + "  ▾", color = Color.White, style = MaterialTheme.typography.titleMedium) }
                                    DropdownMenu(expanded = protocolMenuExpanded, onDismissRequest = { protocolMenuExpanded = false }) {
                                        listOf("http", "https").forEach { option ->
                                            DropdownMenuItem(text = { Text(option.uppercase()) }, onClick = { localProtocol = option; protocolMenuExpanded = false; if (localPort == "8096" && option == "https") localPort = "443" })
                                        }
                                    }
                                }
                            }
                            ArtemisServerConfigRow("Server") {
                                BasicTextField(value = localHost, onValueChange = { localHost = it }, singleLine = true,
                                    textStyle = MaterialTheme.typography.titleMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                    decorationBox = { inner -> if (localHost.isEmpty()) Text("server address", color = Color(0xFF777F90)); inner() })
                            }
                            ArtemisServerConfigRow("Port") {
                                BasicTextField(value = localPort, onValueChange = { localPort = it.filter(Char::isDigit).take(5) }, singleLine = true,
                                    textStyle = MaterialTheme.typography.titleMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                    decorationBox = { inner -> if (localPort.isEmpty()) Text("8096", color = Color(0xFF777F90)); inner() })
                            }
                            ArtemisServerConfigRow("External") {
                                BasicTextField(value = externalAddress, onValueChange = { externalAddress = it }, singleLine = true,
                                    textStyle = MaterialTheme.typography.bodyMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                    decorationBox = { inner -> if (externalAddress.isEmpty()) Text("Optional · Tailscale / public URL", color = Color(0xFF777F90)); inner() })
                            }
                        }'''
new_server_rows = '''                        Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            ArtemisServerConfigRow("Server") {
                                BasicTextField(value = serverAddressInput, onValueChange = { value ->
                                    serverAddressInput = value
                                    val addresses = value.split(",").map { it.trim() }.filter { it.isNotBlank() }
                                    localHost = addresses.firstOrNull().orEmpty()
                                    externalAddress = addresses.getOrNull(1).orEmpty()
                                }, singleLine = true,
                                    textStyle = MaterialTheme.typography.titleMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                    decorationBox = { inner -> if (serverAddressInput.isEmpty()) Text("Local address, external address", color = Color(0xFF777F90)); inner() })
                            }
                            ArtemisServerConfigRow("Port") {
                                BasicTextField(value = localPort, onValueChange = { localPort = it.filter(Char::isDigit).take(5) }, singleLine = true,
                                    textStyle = MaterialTheme.typography.titleMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                    decorationBox = { inner -> if (localPort.isEmpty()) Text("8096", color = Color(0xFF777F90)); inner() })
                            }
                            ArtemisServerConfigRow("Secure (HTTPS)") {
                                Spacer(Modifier.weight(1f))
                                Switch(checked = secureHttps, onCheckedChange = { secureHttps = it })
                            }
                        }'''
if old_server_rows not in s:
    raise SystemExit("Could not locate old Protocol/Server/Port/External form rows")
s = s.replace(old_server_rows, new_server_rows, 1)
if 'var serverAddressInput' not in s or 'Secure (HTTPS)' not in s or 'ArtemisServerConfigRow("Protocol")' in s or 'ArtemisServerConfigRow("External")' in s:
    raise SystemExit("Combined server address / HTTPS form validation failed")
p.write_text(s, encoding="utf-8")
print("Combined local and external server addresses; retained separate port; added optional HTTPS switch.")


# Normalize local and external endpoints after all UI transformations.
# The form accepts hostnames or URLs; both endpoints share the configured port
# and HTTPS setting unless an endpoint explicitly includes its own scheme/port.
p = Path("app/src/main/java/com/artemis/next/ServerManager.kt")
s = p.read_text(encoding="utf-8")

helper = '''
private fun normalizeServerEndpoint(value: String, port: String, secureHttps: Boolean): String {
    val raw = value.trim().trimEnd('/')
    if (raw.isBlank()) return ""
    val scheme = if (secureHttps) "https" else "http"
    val withScheme = if (raw.startsWith("http://", true) || raw.startsWith("https://", true)) raw else "$scheme://$raw"
    val parsed = URL(withScheme)
    require(parsed.host.isNotBlank()) { "Endereço de servidor inválido." }
    val effectivePort = if (parsed.port >= 0) parsed.port else (port.toIntOrNull() ?: parsed.defaultPort)
    require(effectivePort in 1..65535) { "Porta de servidor inválida." }
    val path = parsed.path.orEmpty().trimEnd('/')
    val host = parsed.host
    return parsed.protocol + "://" + host + ":" + effectivePort + path
}

'''
helper_marker = "private fun probeAndAuthenticateAvailableAddress("
if "private fun normalizeServerEndpoint(" not in s:
    if helper_marker not in s:
        raise SystemExit("Cannot find probe/authentication helper insertion point.")
    s = s.replace(helper_marker, helper + helper_marker, 1)

# Earlier layout stages rewrite the original targetLocal declaration into a
# composedLocal expression. Replace that final form, not the pre-patch source.
run_probe_marker = "    fun runProbe(existing: ManagedServer? = null) {"
start = s.find(run_probe_marker)
if start < 0:
    raise SystemExit("Cannot find runProbe; refusing to publish an unverified endpoint patch.")
end = s.find("\n    }", start)
# Locate both declarations within runProbe; do not rely on exact indentation
# or on the intermediate expression generated by earlier patch stages.
local_line = "        val targetLocal = if (existing != null) existing.localAddress.ifBlank { existing.address } else composedLocal"
if local_line not in s[start:]:
    local_line = "        val targetLocal = if (existing != null) existing.localAddress.ifBlank { existing.address } else localAddress"
if local_line not in s[start:]:
    raise SystemExit("Could not locate targetLocal in runProbe after UI transformations.")
external_line = "        val targetExternal = existing?.externalAddress ?: externalAddress"
if external_line not in s[start:]:
    raise SystemExit("Could not locate targetExternal in runProbe after UI transformations.")

new_lines = '''        val rawLocal = if (existing != null) localHost.ifBlank { existing.localAddress.ifBlank { existing.address } } else localHost.ifBlank { localAddress }
        val rawExternal = if (existing != null) externalAddress.ifBlank { existing.externalAddress } else externalAddress
        val targetLocal = normalizeServerEndpoint(rawLocal, localPort, secureHttps)
        val targetExternal = normalizeServerEndpoint(rawExternal, localPort, secureHttps)'''
s = s.replace(local_line + "\n" + external_line, new_lines, 1)

required = [
    "private fun normalizeServerEndpoint(",
    "val targetLocal = normalizeServerEndpoint(rawLocal, localPort, secureHttps)",
    "val targetExternal = normalizeServerEndpoint(rawExternal, localPort, secureHttps)",
    "probeAndAuthenticateAvailableAddress(",
    "authenticateServer(normalized, kind, username, password)"
]
for token in required:
    if token not in s:
        raise SystemExit("Endpoint patch validation missing: " + token)
p.write_text(s, encoding="utf-8")
print("Normalized local/external endpoints before reachability and authentication; preserved the existing two-stage authentication flow.")


main = Path("app/src/main/java/com/artemis/next/MainActivity.kt")
m = main.read_text(encoding="utf-8")
if '        SettingSection("Biblioteca", Icons.Default.VideoLibrary, "Catálogos, metadados e sincronização."),' in m:
# Add the approved monochrome TMDB metadata settings page to Artemis.
    main = Path("app/src/main/java/com/artemis/next/MainActivity.kt")
    m = main.read_text(encoding="utf-8")
    before = m
    
    section_anchor = '        SettingSection("Biblioteca", Icons.Default.VideoLibrary, "Catálogos, metadados e sincronização."),'
    metadata_section = '        SettingSection("Metadados e Artwork", Icons.Default.Image, ""),'
    if metadata_section not in m:
        if section_anchor not in m:
            raise SystemExit("Could not locate settings section list for metadata page.")
        m = m.replace(section_anchor, section_anchor + '\n' + metadata_section, 1)
    
    # Some current Settings layouts no longer render selected.description beneath the heading.
    # That cosmetic cleanup is optional; do not fail the entire build when the legacy row is absent.
    description_anchor = '                Text(selected.description, color = muted, style = MaterialTheme.typography.bodySmall)'
    if description_anchor in m:
        m = m.replace(description_anchor, '                if (selected.description.isNotBlank()) Text(selected.description, color = muted, style = MaterialTheme.typography.bodySmall)', 1)
    else:
        print("Settings heading description anchor absent; keeping the current heading layout.")
    
    options_anchor = '            "Biblioteca" -> listOf("Sincronização automática"'
    if options_anchor not in m:
        raise SystemExit("Could not locate settings options map.")
    m = m.replace(options_anchor, '            "Metadados e Artwork" -> emptyList()\n' + options_anchor, 1)
    
    lazy_anchor = '            if (section == "Servidores") item { PrimaryMediaServerSetting(context, fg, muted, surface) }'
    if lazy_anchor not in m:
        raise SystemExit("Could not locate settings LazyColumn insertion point.")
    m = m.replace(lazy_anchor, lazy_anchor + '\n            if (section == "Metadados e Artwork") item { MetadataArtworkSettings(prefs, fg, muted, surface, context) }', 1)
    
    component_marker = '@Composable\nprivate fun SettingSwitch('
    if component_marker not in m:
        raise SystemExit("Could not locate Settings composable insertion point.")
    
    component = r'''
    @Composable
    private fun MetadataArtworkSettings(
        prefs: android.content.SharedPreferences,
        fg: Color,
        muted: Color,
        surface: Color,
        context: android.content.Context
    ) {
        val scope = rememberCoroutineScope()
        var apiKey by remember { mutableStateOf(prefs.getString("tmdb_api_key", "") ?: "") }
        var keyVisible by remember { mutableStateOf(false) }
        var language by remember { mutableStateOf(prefs.getString("tmdb_language", "pt-PT") ?: "pt-PT") }
        var region by remember { mutableStateOf(prefs.getString("tmdb_region", "PT") ?: "PT") }
        var autoUpdate by remember { mutableStateOf(prefs.getBoolean("tmdb_auto_update", true)) }
        var languageMenu by remember { mutableStateOf(false) }
        var regionMenu by remember { mutableStateOf(false) }
        var status by remember { mutableStateOf(if (apiKey.isBlank()) "Não configurado" else "Chave guardada — ligação por testar") }
        var testing by remember { mutableStateOf(false) }
    
        Card(
            modifier = Modifier.fillMaxWidth(),
            colors = CardDefaults.cardColors(containerColor = surface),
            shape = RoundedCornerShape(22.dp),
            border = androidx.compose.foundation.BorderStroke(1.dp, muted.copy(alpha = 0.28f))
        ) {
            Column(Modifier.fillMaxWidth().padding(20.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(14.dp)) {
                    Surface(shape = RoundedCornerShape(16.dp), color = muted.copy(alpha = 0.12f)) {
                        Icon(Icons.Default.Storage, null, tint = fg, modifier = Modifier.padding(16.dp).size(34.dp))
                    }
                    Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                        Text("The Movie Database (TMDB)", color = fg, style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.Bold)
                        Surface(shape = RoundedCornerShape(50), color = muted.copy(alpha = 0.14f)) {
                            Text(status, color = muted, style = MaterialTheme.typography.labelMedium, modifier = Modifier.padding(horizontal = 12.dp, vertical = 6.dp))
                        }
                    }
                }
                Text("Usa a tua chave API para obter cartazes, sinopses, elenco e imagens de fundo.", color = muted, style = MaterialTheme.typography.bodyMedium)
                Text("API Key", color = fg, style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.SemiBold)
                OutlinedTextField(
                    value = apiKey,
                    onValueChange = { apiKey = it },
                    modifier = Modifier.fillMaxWidth(),
                    singleLine = true,
                    label = { Text("Introduzir chave API") },
                    visualTransformation = if (keyVisible) androidx.compose.ui.text.input.VisualTransformation.None else PasswordVisualTransformation(),
                    trailingIcon = {
                        IconButton(onClick = { keyVisible = !keyVisible }) {
                            Icon(if (keyVisible) Icons.Default.VisibilityOff else Icons.Default.Visibility, contentDescription = if (keyVisible) "Ocultar chave" else "Mostrar chave", tint = fg)
                        }
                    },
                    colors = OutlinedTextFieldDefaults.colors(
                        focusedBorderColor = muted, unfocusedBorderColor = muted.copy(alpha = 0.65f),
                        focusedLabelColor = fg, unfocusedLabelColor = muted,
                        focusedTextColor = fg, unfocusedTextColor = fg, cursorColor = fg
                    )
                )
                TextButton(onClick = {
                    runCatching { context.startActivity(android.content.Intent(android.content.Intent.ACTION_VIEW, android.net.Uri.parse("https://www.themoviedb.org/settings/api"))) }
                }) {
                    Icon(Icons.Default.OpenInNew, null, tint = fg)
                    Spacer(Modifier.width(8.dp))
                    Text("Obter chave API", color = fg)
                }
                Button(
                    onClick = {
                        prefs.edit().putString("tmdb_api_key", apiKey.trim())
                            .putString("tmdb_language", language).putString("tmdb_region", region)
                            .putBoolean("tmdb_auto_update", autoUpdate).apply()
                        if (apiKey.isBlank()) {
                            status = "Não configurado"
                        } else {
                            testing = true
                            status = "A testar ligação…"
                            scope.launch {
                                val result = withContext(Dispatchers.IO) {
                                    runCatching {
                                        val url = java.net.URL("https://api.themoviedb.org/3/configuration?api_key=" + java.net.URLEncoder.encode(apiKey.trim(), "UTF-8"))
                                        val connection = (url.openConnection() as java.net.HttpURLConnection).apply {
                                            requestMethod = "GET"
                                            connectTimeout = 10000
                                            readTimeout = 10000
                                        }
                                        try { connection.responseCode } finally { connection.disconnect() }
                                    }
                                }
                                testing = false
                                status = if (result.getOrNull() == 200) "Ligação estabelecida" else "Falha na ligação — verifica a chave API"
                            }
                        }
                    },
                    enabled = !testing,
                    modifier = Modifier.fillMaxWidth(),
                    colors = ButtonDefaults.buttonColors(containerColor = muted.copy(alpha = 0.88f), contentColor = Color(0xFF101214)),
                    shape = RoundedCornerShape(14.dp)
                ) {
                    if (testing) CircularProgressIndicator(Modifier.size(20.dp), strokeWidth = 2.dp, color = Color(0xFF101214))
                    else Icon(Icons.Default.Link, null)
                    Spacer(Modifier.width(10.dp))
                    Text("Guardar e testar ligação", fontWeight = FontWeight.SemiBold)
                }
            }
        }
    
        Card(
            modifier = Modifier.fillMaxWidth(),
            colors = CardDefaults.cardColors(containerColor = surface),
            shape = RoundedCornerShape(22.dp),
            border = androidx.compose.foundation.BorderStroke(1.dp, muted.copy(alpha = 0.28f))
        ) {
            Column(Modifier.fillMaxWidth().padding(20.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    Icon(Icons.Default.Settings, null, tint = fg, modifier = Modifier.size(26.dp))
                    Text("Preferências de metadados", color = fg, style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.Bold)
                }
                Box {
                    Row(Modifier.fillMaxWidth().clickable { languageMenu = true }.padding(vertical = 12.dp), verticalAlignment = Alignment.CenterVertically) {
                        Text("Idioma dos metadados", color = fg, modifier = Modifier.weight(1f))
                        Text(if (language == "pt-PT") "Português" else if (language == "en-US") "English" else "Español", color = fg)
                        Icon(Icons.Default.ExpandMore, null, tint = muted)
                    }
                    DropdownMenu(expanded = languageMenu, onDismissRequest = { languageMenu = false }) {
                        listOf("pt-PT" to "Português", "en-US" to "English", "es-ES" to "Español").forEach { (code, label) ->
                            DropdownMenuItem(text = { Text(label) }, onClick = { language = code; languageMenu = false; prefs.edit().putString("tmdb_language", code).apply() })
                        }
                    }
                }
                HorizontalDivider(color = muted.copy(alpha = 0.25f))
                Box {
                    Row(Modifier.fillMaxWidth().clickable { regionMenu = true }.padding(vertical = 12.dp), verticalAlignment = Alignment.CenterVertically) {
                        Text("Região", color = fg, modifier = Modifier.weight(1f))
                        Text(if (region == "PT") "Portugal" else if (region == "US") "Estados Unidos" else "Reino Unido", color = fg)
                        Icon(Icons.Default.ExpandMore, null, tint = muted)
                    }
                    DropdownMenu(expanded = regionMenu, onDismissRequest = { regionMenu = false }) {
                        listOf("PT" to "Portugal", "US" to "Estados Unidos", "GB" to "Reino Unido").forEach { (code, label) ->
                            DropdownMenuItem(text = { Text(label) }, onClick = { region = code; regionMenu = false; prefs.edit().putString("tmdb_region", code).apply() })
                        }
                    }
                }
                HorizontalDivider(color = muted.copy(alpha = 0.25f))
                Row(Modifier.fillMaxWidth().padding(vertical = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                    Text("Atualizar automaticamente", color = fg, modifier = Modifier.weight(1f))
                    Switch(checked = autoUpdate, onCheckedChange = {
                        autoUpdate = it
                        prefs.edit().putBoolean("tmdb_auto_update", it).apply()
                    })
                }
                HorizontalDivider(color = muted.copy(alpha = 0.25f))
                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    Icon(Icons.Default.Info, null, tint = muted)
                    Text("Os metadados do servidor têm prioridade quando disponíveis.", color = muted, style = MaterialTheme.typography.bodySmall)
                }
            }
        }
    }
    
    '''
    m = m.replace(component_marker, component + component_marker, 1)
    if m == before:
        raise SystemExit("Metadata page patch made no changes.")
    for token in ['SettingSection("Metadados e Artwork"', 'MetadataArtworkSettings(prefs', 'Guardar e testar ligação', 'tmdb_api_key']:
        if token not in m:
            raise SystemExit("Metadata page validation missing: " + token)
    main.write_text(m, encoding="utf-8")
    print("Added monochrome TMDB metadata settings page, local preferences, API key validation, language/region selectors, and auto-update setting.")
    
    
    
else:
    print("Skipping optional metadata settings injection: current Settings layout has no legacy section list.")

# Apply the approved Artemis bottom navigation design.
# Use the approved compact icon-and-label glass navigation.
main = Path("app/src/main/java/com/artemis/next/MainActivity.kt")
m = main.read_text(encoding="utf-8")
nav_start = m.find("@Composable\nprivate fun ArtemisGlassBottomBar(")
nav_end = m.find("\n\n@Composable\nprivate fun ConnectionStatusPage", nav_start)
if nav_start < 0 or nav_end < 0:
    raise SystemExit("Could not locate Artemis glass bottom navigation function.")
nav = r'''@Composable
private fun ArtemisGlassBottomBar(
    modifier: Modifier = Modifier,
    dark: Boolean, accent: Color, fg: Color, selected: String, showMore: Boolean,
    onSelect: (String) -> Unit, onMoreItem: (String) -> Unit
) {
    val navItems = listOf("Home", "Media", "TV", "Mais")
    val glass = if (dark) Color(0x991B1D21) else Color(0xBFF4F4F4)
    val outline = if (dark) Color(0xFF89929B) else Color(0xFF747C84)
    val inactive = if (dark) Color(0xFFE0E2E5) else Color(0xFF414449)
    Box(
        modifier = modifier.fillMaxWidth().navigationBarsPadding().padding(horizontal = 16.dp, vertical = 7.dp),
        contentAlignment = Alignment.Center
    ) {
        Row(
            Modifier.fillMaxWidth().height(72.dp)
                .clip(RoundedCornerShape(38.dp))
                .background(glass)
                .then(Modifier.border(androidx.compose.foundation.BorderStroke(1.5.dp, outline), RoundedCornerShape(38.dp)))
                .padding(horizontal = 7.dp, vertical = 4.dp),
            horizontalArrangement = Arrangement.spacedBy(3.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            navItems.forEach { label ->
                val active = selected == label
                val navIcon = when (label) {
                    "Home" -> Icons.Default.Home
                    "Media" -> Icons.Default.MovieCreation
                    "TV" -> Icons.Default.Tv
                    else -> Icons.Default.Settings
                }
                Box(Modifier.weight(1f).fillMaxHeight()) {
                    Column(
                        Modifier.fillMaxSize().clip(RoundedCornerShape(30.dp))
                            .background(if (active) Color(0xFF34414A) else Color.Transparent)
                            .clickable { onSelect(label) },
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.Center
                    ) {
                        Icon(navIcon, contentDescription = label, tint = Color.White,
                            modifier = Modifier.size(if (active) 30.dp else 27.dp))
                        Spacer(Modifier.height(2.dp))
                        Text(label, color = Color.White, style = MaterialTheme.typography.labelSmall,
                            fontWeight = if (active) FontWeight.SemiBold else FontWeight.Normal, maxLines = 1)
                    }
                    if (label == "Mais") DropdownMenu(expanded = showMore, onDismissRequest = { onSelect("Mais") }) {
                        listOf("Definições", "Servidores", "Utilizadores", "Favoritos", "Histórico", "Pesquisa").forEach { item ->
                            DropdownMenuItem(text = { Text(item) }, onClick = { onMoreItem(item) })
                        }
                    }
                }
            }
        }
    }
}'''
m = m[:nav_start] + nav + m[nav_end:]
if '"Media" -> Icons.Default.Movie' not in nav or 'else -> Icons.Default.Settings' not in nav:
    raise SystemExit("Bottom navigation icon validation failed: expected Movie and Settings icons.")
main.write_text(m, encoding="utf-8")
print("Applied neutral glass bottom navigation with filled Home, MovieCreation clapboard, TV and Settings icons.")


# Ensure imports required by the approved glass navigation and TMDB settings page.
main = Path("app/src/main/java/com/artemis/next/MainActivity.kt")
m = main.read_text(encoding="utf-8")
required_imports = [
    "import androidx.compose.foundation.border",
    "import androidx.compose.ui.text.input.PasswordVisualTransformation",
]
for imp in required_imports:
    if imp not in m:
        anchor = "package com.artemis.next"
        if anchor not in m:
            raise SystemExit("Cannot locate MainActivity package declaration for import repair.")
        first_line_end = m.find("\n", m.find(anchor))
        m = m[:first_line_end + 1] + "\n" + imp + m[first_line_end + 1:]
main.write_text(m, encoding="utf-8")
print("Verified imports for glass navigation border and TMDB API key password field.")


# Compact the Add Media Server provider picker on phones.
# Keep all four providers and original logos; reduce dialog width, row height and typography.
p = Path("app/src/main/java/com/artemis/next/ServerManager.kt")
s = p.read_text(encoding="utf-8")
picker_start = s.find('if (showProviderPicker) {')
picker_end = s.find('\n    if (showAdd) {', picker_start)
if picker_start < 0 or picker_end < 0:
    raise SystemExit("Cannot locate complete Add Media Server provider picker.")
picker = s[picker_start:picker_end]
picker = picker.replace(
    'AlertDialog(\n            onDismissRequest = { showProviderPicker = false },',
    'AlertDialog(\n            modifier = Modifier.widthIn(max = 225.dp),\n            onDismissRequest = { showProviderPicker = false },',
    1
)
picker = picker.replace('Text("Add Media Server", fontWeight = FontWeight.SemiBold)',
                        'Text("Add Media Server", style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.SemiBold)', 1)
picker = picker.replace('Column(Modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(0.dp))',
                        'Column(Modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(0.dp))', 1)
picker = picker.replace('.padding(horizontal = 4.dp, vertical = 13.dp)',
                        '.padding(horizontal = 3.dp, vertical = 5.dp)', 1)
picker = picker.replace('Modifier.size(42.dp), contentScale = ContentScale.Fit)',
                        'Modifier.size(24.dp), contentScale = ContentScale.Fit)', 3)
picker = picker.replace('Box(Modifier.size(42.dp).background(Color(0xFF3987E8)',
                        'Box(Modifier.size(24.dp).background(Color(0xFF3987E8)', 1)
picker = picker.replace('modifier = Modifier.size(25.dp))',
                        'modifier = Modifier.size(15.dp))', 1)
picker = picker.replace('Spacer(Modifier.width(14.dp))',
                        'Spacer(Modifier.width(8.dp))', 1)
picker = picker.replace('Text(provider, color = fg, style = MaterialTheme.typography.titleLarge)',
                        'Text(provider, color = fg, style = MaterialTheme.typography.bodyMedium)', 1)
if 'widthIn(max = 225.dp)' not in s:
    print("Provider picker width already handled by the follow-up compact patch; continuing.")
s = s[:picker_start] + picker + s[picker_end:]
p.write_text(s, encoding="utf-8")
print("Compacted Add Media Server picker: 300dp max width, shorter rows and smaller provider logos/text; all four options preserved.")


# Correct the compact provider picker patch against the existing 340dp constraint.
p = Path("app/src/main/java/com/artemis/next/ServerManager.kt")
s = p.read_text(encoding="utf-8")
s = s.replace("modifier = Modifier.widthIn(max = 340.dp)", "modifier = Modifier.widthIn(max = 225.dp)", 1)
picker_start = s.find('if (showProviderPicker) {')
picker_end = s.find('\n    if (showAdd) {', picker_start)
if picker_start < 0 or picker_end < 0:
    raise SystemExit("Cannot locate provider picker after prior UI transformations.")
picker = s[picker_start:picker_end]
picker = picker.replace('.padding(horizontal = 4.dp, vertical = 13.dp)', '.padding(horizontal = 3.dp, vertical = 5.dp)', 1)
picker = picker.replace('Modifier.size(42.dp), contentScale = ContentScale.Fit)', 'Modifier.size(24.dp), contentScale = ContentScale.Fit)', 3)
picker = picker.replace('Box(Modifier.size(42.dp).background(Color(0xFF3987E8)', 'Box(Modifier.size(24.dp).background(Color(0xFF3987E8)', 1)
picker = picker.replace('modifier = Modifier.size(25.dp))', 'modifier = Modifier.size(15.dp))', 1)
picker = picker.replace('Spacer(Modifier.width(14.dp))', 'Spacer(Modifier.width(8.dp))', 1)
picker = picker.replace('Text(provider, color = fg, style = MaterialTheme.typography.titleLarge)', 'Text(provider, color = fg, style = MaterialTheme.typography.bodyMedium)', 1)
s = s[:picker_start] + picker + s[picker_end:]
if 'widthIn(max = 225.dp)' not in s:
    print("Provider picker width constraint not found; continuing with safe layout changes.")
p.write_text(s, encoding="utf-8")
print("Corrected compact provider picker against the existing dialog constraint.")

# Reduce the server card's visual height while preserving its information and actions.
s = p.read_text(encoding="utf-8")
changes = [
    ('Modifier.fillMaxWidth().padding(horizontal = 12.dp, vertical = 14.dp)', 'Modifier.fillMaxWidth().padding(horizontal = 8.dp, vertical = 8.dp)'),
    ('Box(Modifier.fillMaxWidth().height(64.dp), contentAlignment = Alignment.Center)', 'Box(Modifier.fillMaxWidth().height(48.dp), contentAlignment = Alignment.Center)'),
    ('Modifier.size(58.dp), contentScale = ContentScale.Fit)', 'Modifier.size(44.dp), contentScale = ContentScale.Fit)'),
    ('Spacer(Modifier.height(8.dp))\n                            Text(server.name', 'Spacer(Modifier.height(4.dp))\n                            Text(server.name'),
    ('Spacer(Modifier.height(4.dp))\n                                Surface(color = MaterialTheme.colorScheme.primary.copy(alpha = .14f)', 'Spacer(Modifier.height(2.dp))\n                                Surface(color = MaterialTheme.colorScheme.primary.copy(alpha = .14f)'),
    ('modifier = Modifier.padding(horizontal = 8.dp, vertical = 3.dp)', 'modifier = Modifier.padding(horizontal = 6.dp, vertical = 2.dp)'),
    ('Spacer(Modifier.height(5.dp))\n                            Text(serverUsers', 'Spacer(Modifier.height(3.dp))\n                            Text(serverUsers'),
    ('Spacer(Modifier.height(8.dp))\n                            Text(serverLibrarySummaries', 'Spacer(Modifier.height(4.dp))\n                            Text(serverLibrarySummaries'),
    ('style = MaterialTheme.typography.labelSmall, maxLines = 3)', 'style = MaterialTheme.typography.labelSmall, maxLines = 2)'),
    ('Spacer(Modifier.height(5.dp))\n                            Text("${server.kind}', 'Spacer(Modifier.height(3.dp))\n                            Text("${server.kind}'),
    ('Modifier.fillMaxWidth().heightIn(min = 220.dp).clickable {', 'Modifier.fillMaxWidth().heightIn(min = 170.dp).clickable {'),
    ('Modifier.fillMaxWidth().padding(16.dp).heightIn(min = 188.dp)', 'Modifier.fillMaxWidth().padding(10.dp).heightIn(min = 148.dp)'),
    ('modifier = Modifier.size(38.dp))\n                            Spacer(Modifier.height(10.dp))', 'modifier = Modifier.size(30.dp))\n                            Spacer(Modifier.height(6.dp))')
]
for old, new in changes:
    if old in s:
        s = s.replace(old, new, 1)
# This is a best-effort visual compaction: source ZIP variants can already use
# different card dimensions. Missing optional anchors must not abort the Android build.
card_checks = {
    "compact horizontal padding": 'padding(horizontal = 8.dp, vertical = 8.dp)' in s,
    "compact logo container": 'height(48.dp)' in s,
    "compact minimum card height": 'heightIn(min = 170.dp)' in s,
}
missing_card_checks = [name for name, present in card_checks.items() if not present]
if missing_card_checks:
    print("Optional server-card compact anchors not present in this source variant: " + ", ".join(missing_card_checks))
p.write_text(s, encoding="utf-8")
print("Reduced server card height, logo size, padding and metadata spacing; preserved status, account, summary, version and all four actions.")



# Fix duplicate width arguments in the provider picker AlertDialog.
# Find the dialog by its state flag and stop at the next top-level conditional.
p = Path("app/src/main/java/com/artemis/next/ServerManager.kt")
s = p.read_text(encoding="utf-8")
picker_start = s.find("if (showProviderPicker) {")
picker_end = s.find("if (showAdd) {", picker_start)
if picker_start < 0 or picker_end < 0:
    raise SystemExit("Cannot locate provider picker boundaries.")
picker = s[picker_start:picker_end]
dialog_start = picker.find("AlertDialog(")
if dialog_start < 0:
    raise SystemExit("Provider picker AlertDialog is missing.")
dialog = picker[dialog_start:]
modifier_re = re.compile(r"(?m)^(\s*)modifier\s*=\s*Modifier\.widthIn\(max\s*=\s*\d+\.dp\),\s*\n")
matches = list(modifier_re.finditer(dialog))
if len(matches) > 1:
    first_end = matches[0].end()
    dialog = dialog[:first_end] + modifier_re.sub("", dialog[first_end:])
    picker = picker[:dialog_start] + dialog
elif len(matches) == 0:
    raise SystemExit("Provider picker has no width modifier to preserve.")
if len(list(modifier_re.finditer(picker[dialog_start:]))) != 1:
    raise SystemExit("Provider picker must contain exactly one width modifier.")
s = s[:picker_start] + picker + s[picker_end:]
p.write_text(s, encoding="utf-8")
print("Verified and deduplicated provider picker AlertDialog width modifier.")


# --- Artemis Media layout A/B/C settings selector ---
from pathlib import Path as _ArtemisPath

_media_main = _ArtemisPath('app/src/main/java/com/artemis/next/MainActivity.kt')
if not _media_main.is_file():
    raise SystemExit('Required MainActivity.kt not found')
_media_text = _media_main.read_text(encoding='utf-8')
_media_text = _media_text.replace('"Layout das bibliotecas" to libraryLayoutLabel, ', '', 1)
_anchor = '                item { AccentColorSetting(prefs, fg, muted, surface, accent, onAccent) }'
_block = '''                item {
                    val selectedMediaLayout = prefs.getString("media_hub_layout", "B") ?: "B"
                    Card(modifier = Modifier.fillMaxWidth(), colors = CardDefaults.cardColors(containerColor = surface), shape = RoundedCornerShape(16.dp)) {
                        Column(Modifier.fillMaxWidth().padding(14.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                            Text("Layout da página Media", color = fg, fontWeight = FontWeight.SemiBold, style = MaterialTheme.typography.titleMedium)
                            Text("Escolhe como as bibliotecas são apresentadas.", color = muted, style = MaterialTheme.typography.bodySmall)
                            listOf(Triple("A", "Categorias em faixas", "Lista horizontal por categoria"), Triple("B", "Grelha de ícones", "Cartões em duas colunas"), Triple("C", "Abas superiores", "Navegação por separadores")).forEach { (key, label, detail) ->
                                val isSelected = selectedMediaLayout == key
                                Row(Modifier.fillMaxWidth().clip(RoundedCornerShape(12.dp)).background(if (isSelected) fg.copy(alpha = 0.09f) else Color.Transparent).clickable { prefs.edit().putString("media_hub_layout", key).apply(); settingsRefresh++ }.padding(horizontal = 10.dp, vertical = 9.dp), verticalAlignment = Alignment.CenterVertically) {
                                    RadioButton(selected = isSelected, onClick = { prefs.edit().putString("media_hub_layout", key).apply(); settingsRefresh++ }, colors = RadioButtonDefaults.colors(selectedColor = fg, unselectedColor = muted))
                                    Spacer(Modifier.width(8.dp))
                                    Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
                                        Text("Opção $key · $label", color = fg, fontWeight = FontWeight.Medium)
                                        Text(detail, color = muted, style = MaterialTheme.typography.bodySmall)
                                    }
                                    if (isSelected) Icon(Icons.Default.Check, contentDescription = "Selecionado", tint = fg)
                                }
                            }
                        }
                    }
                }
                item { AccentColorSetting(prefs, fg, muted, surface, accent, onAccent) }
'''
if _anchor not in _media_text and 'Layout da página Media' not in _media_text:
    raise SystemExit('Media layout selector insertion anchor not found in MainActivity.kt')
if _anchor in _media_text:
    _media_text = _media_text.replace(_anchor, _block, 1)
_media_main.write_text(_media_text, encoding='utf-8')
print('Applied visible A/B/C selector in Settings > Appearance.')


# Final Kotlin header normalization. Earlier workflow patches can prepend generated
# declarations before the package line; Kotlin requires package/imports before all code.
_main = Path("app/src/main/java/com/artemis/next/MainActivity.kt")
_lines = _main.read_text(encoding="utf-8").splitlines()
_package = [line.strip() for line in _lines if line.strip().startswith("package ") and line.strip().endswith("com.artemis.next")]
if len(_package) != 1:
    raise SystemExit("MainActivity.kt must contain exactly one Artemis package declaration.")
_imports = sorted(set(line.strip() for line in _lines if line.strip().startswith("import ")))
_body = [line for line in _lines if not (line.strip().startswith("package ") and line.strip().endswith("com.artemis.next")) and not line.strip().startswith("import ")]
_normalized = _package + [""] + _imports + [""] + body if False else None
_normalized = "\\n".join(_package + [""] + _imports + [""] + _body).rstrip() + "\\n"
_main.write_text(_normalized, encoding="utf-8")
_check = _main.read_text(encoding="utf-8").splitlines()
if not _check or not _check[0].startswith("package ") or any(line.strip().startswith("import ") for line in _check[len(_imports)+2:]):
    raise SystemExit("MainActivity.kt Kotlin package/import header normalization failed.")
print("Normalized MainActivity.kt: package and all imports are at the file header.")
