from pathlib import Path

p = Path("app/src/main/java/com/artemis/next/IptvPlayerActivity.kt")
s = p.read_text(encoding="utf-8")

def replace_once(old, new, label):
    global s
    if old not in s:
        raise SystemExit("Cannot apply music player change: " + label)
    s = s.replace(old, new, 1)

nl = chr(10)
replace_once("import androidx.compose.foundation.horizontalScroll" + nl,
             "import androidx.compose.foundation.horizontalScroll" + nl + "import androidx.compose.foundation.verticalScroll" + nl,
             "vertical scrolling import")
replace_once("import androidx.compose.material.icons.filled.FavoriteBorder" + nl,
             "import androidx.compose.material.icons.filled.FavoriteBorder" + nl
             + "import androidx.compose.material.icons.filled.Favorite" + nl
             + "import androidx.compose.material3.DropdownMenu" + nl
             + "import androidx.compose.material3.DropdownMenuItem" + nl,
             "favorite and overflow menu imports")
replace_once("queue = musicQueue, onClose = { finish() }",
             "queue = musicQueue, context = this@IptvPlayerActivity, onClose = { finish() }",
             "pass activity context")
replace_once("    queue: List<MusicQueueTrack>," + nl + "    onClose: () -> Unit",
             "    queue: List<MusicQueueTrack>," + nl + "    context: android.content.Context," + nl + "    onClose: () -> Unit",
             "music player context parameter")
replace_once("    var repeat by androidx.compose.runtime.remember { mutableStateOf(false) }" + nl,
             """    var repeat by androidx.compose.runtime.remember { mutableStateOf(false) }
    var favorite by androidx.compose.runtime.remember {
        val key = musicFavoriteKey(title, artworkUrl, queue.firstOrNull()?.id.orEmpty())
        mutableStateOf(context.getSharedPreferences("artemis_music", android.content.Context.MODE_PRIVATE).getBoolean(key, false))
    }
    var menuExpanded by androidx.compose.runtime.remember { mutableStateOf(false) }
    val favoriteKey = remember(title, artworkUrl, queue) { musicFavoriteKey(title, artworkUrl, queue.firstOrNull()?.id.orEmpty()) }
""", "persistent favorite and menu state")
replace_once("Row(Modifier.fillMaxWidth().padding(top = 8.dp), verticalAlignment = Alignment.CenterVertically)",
             "Row(Modifier.fillMaxWidth().padding(top = 18.dp), verticalAlignment = Alignment.CenterVertically)",
             "lower player heading")
replace_once('IconButton(onClick = { }) { Icon(Icons.Default.MoreHoriz, "Mais opções", tint = ink) }',
             """Box {
                    IconButton(onClick = { menuExpanded = true }) { Icon(Icons.Default.MoreHoriz, "Mais opções", tint = ink) }
                    DropdownMenu(expanded = menuExpanded, onDismissRequest = { menuExpanded = false }) {
                        DropdownMenuItem(text = { Text(if (favorite) "Remover dos favoritos" else "Adicionar aos favoritos") }, onClick = {
                            favorite = !favorite
                            context.getSharedPreferences("artemis_music", android.content.Context.MODE_PRIVATE).edit().putBoolean(favoriteKey, favorite).apply()
                            menuExpanded = false
                        })
                        DropdownMenuItem(text = { Text(if (shuffle) "Desativar aleatório" else "Ativar aleatório") }, onClick = {
                            shuffle = !shuffle; player?.shuffleModeEnabled = shuffle; menuExpanded = false
                        })
                        DropdownMenuItem(text = { Text(if (repeat) "Desativar repetição" else "Repetir faixa") }, onClick = {
                            repeat = !repeat; player?.repeatMode = if (repeat) Player.REPEAT_MODE_ONE else Player.REPEAT_MODE_OFF; menuExpanded = false
                        })
                        DropdownMenuItem(text = { Text("Partilhar faixa") }, onClick = {
                            menuExpanded = false
                            val share = android.content.Intent(android.content.Intent.ACTION_SEND).apply {
                                type = "text/plain"
                                putExtra(android.content.Intent.EXTRA_TEXT, "$title — Artemis Sound")
                            }
                            context.startActivity(android.content.Intent.createChooser(share, "Partilhar faixa"))
                        })
                    }
                }""", "functional overflow menu")
replace_once('IconButton(onClick = { }) { Icon(Icons.Default.FavoriteBorder, "Adicionar aos favoritos", tint = ink, modifier = Modifier.size(25.dp)) }',
             """IconButton(onClick = {
                    favorite = !favorite
                    context.getSharedPreferences("artemis_music", android.content.Context.MODE_PRIVATE).edit().putBoolean(favoriteKey, favorite).apply()
                }) {
                    Icon(if (favorite) Icons.Default.Favorite else Icons.Default.FavoriteBorder,
                        if (favorite) "Remover dos favoritos" else "Adicionar aos favoritos",
                        tint = if (favorite) Color(0xFFFF6B78) else ink, modifier = Modifier.size(25.dp))
                }""", "working favorite toggle")
replace_once("modifier = Modifier.fillMaxWidth().heightIn(max = 150.dp)",
             "modifier = Modifier.fillMaxWidth().heightIn(max = 230.dp)", "queue panel height")
old_queue = """                        upcomingTracks.take(3).forEachIndexed { offset, track ->
                            val index = currentQueueIndex + 1 + offset
                            Row(Modifier.fillMaxWidth().clickable { player?.seekTo(index, 0L); player?.play() }.padding(vertical = 2.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(9.dp)) {
                                AsyncImage(model = track.artwork, contentDescription = track.name, modifier = Modifier.size(34.dp).clip(RoundedCornerShape(7.dp)), contentScale = androidx.compose.ui.layout.ContentScale.Crop)
                                Text(track.name, color = if (index == currentQueueIndex) cyan else ink, fontSize = 12.sp, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f))
                                Icon(Icons.Default.PlayArrow, null, tint = muted, modifier = Modifier.size(15.dp))
                            }
                        }"""
new_queue = """                        Column(Modifier.fillMaxWidth().heightIn(max = 174.dp).verticalScroll(rememberScrollState()), verticalArrangement = Arrangement.spacedBy(5.dp)) {
                            upcomingTracks.forEachIndexed { offset, track ->
                                val index = currentQueueIndex + 1 + offset
                                Row(Modifier.fillMaxWidth().clickable {
                                    player?.seekTo(index, 0L); player?.play(); playing = true
                                }.padding(vertical = 3.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(9.dp)) {
                                    AsyncImage(model = track.artwork, contentDescription = track.name, modifier = Modifier.size(36.dp).clip(RoundedCornerShape(7.dp)), contentScale = androidx.compose.ui.layout.ContentScale.Crop)
                                    Text(track.name, color = ink, fontSize = 12.sp, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f))
                                    Icon(Icons.Default.PlayArrow, "Reproduzir ${track.name}", tint = muted, modifier = Modifier.size(15.dp))
                                }
                            }
                        }"""
replace_once(old_queue, new_queue, "scrollable complete upcoming queue")
replace_once("private fun musicTime(milliseconds: Long): String {",
             """private fun musicFavoriteKey(title: String, artwork: String, trackId: String): String {
    val raw = trackId.ifBlank { "$title|$artwork" }
    val digest = java.security.MessageDigest.getInstance("SHA-256").digest(raw.toByteArray())
    return "favorite_${digest.joinToString("") { "%02x".format(it) }}"
}

private fun musicTime(milliseconds: Long): String {""", "stable favorite storage key")

p.write_text(s, encoding="utf-8")
print("Music player corrections applied.")
