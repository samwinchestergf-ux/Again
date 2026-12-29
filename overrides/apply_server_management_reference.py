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
                        @Composable
                        fun ConfigRow(label: String, content: @Composable RowScope.() -> Unit) {
                            Row(
                                Modifier.fillMaxWidth().heightIn(min = 66.dp).background(Color(0xFF1B1F2B), RoundedCornerShape(12.dp)).padding(horizontal = 16.dp, vertical = 8.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                Text(label, color = Color.White, modifier = Modifier.width(150.dp), style = MaterialTheme.typography.titleMedium)
                                Row(Modifier.weight(1f), verticalAlignment = Alignment.CenterVertically, content = content)
                            }
                        }
                        @Composable
                        fun SectionTitle(value: String) {
                            Text(value, color = Color(0xFF9299A8), style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.SemiBold)
                        }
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
                        }'''
new_server_rows = '''                        Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                            ConfigRow("Server") {
                                BasicTextField(value = serverAddressInput, onValueChange = { value ->
                                    serverAddressInput = value
                                    val addresses = value.split(",").map { it.trim() }.filter { it.isNotBlank() }
                                    localHost = addresses.firstOrNull().orEmpty()
                                    externalAddress = addresses.getOrNull(1).orEmpty()
                                }, singleLine = true,
                                    textStyle = MaterialTheme.typography.titleMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                    decorationBox = { inner -> if (serverAddressInput.isEmpty()) Text("Local address, external address", color = Color(0xFF777F90)); inner() })
                            }
                            ConfigRow("Port") {
                                BasicTextField(value = localPort, onValueChange = { localPort = it.filter(Char::isDigit).take(5) }, singleLine = true,
                                    textStyle = MaterialTheme.typography.titleMedium.copy(color = Color.White), modifier = Modifier.fillMaxWidth(),
                                    decorationBox = { inner -> if (localPort.isEmpty()) Text("8096", color = Color(0xFF777F90)); inner() })
                            }
                            ConfigRow("Secure (HTTPS)") {
                                Spacer(Modifier.weight(1f))
                                Switch(checked = secureHttps, onCheckedChange = { secureHttps = it })
                            }
                        }'''
if old_server_rows not in s:
    raise SystemExit("Could not locate old Protocol/Server/Port/External form rows")
s = s.replace(old_server_rows, new_server_rows, 1)
if 'var serverAddressInput' not in s or 'Secure (HTTPS)' not in s or 'ConfigRow("Protocol")' in s or 'ConfigRow("External")' in s:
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
