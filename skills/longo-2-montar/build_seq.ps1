param(
  [string]$In,
  [string]$Out,
  # Faixas de audio do XML (1-based, ja "explodidas": cada estereo = 2 faixas) a remover por estarem vazias.
  [int[]]$DropAudioTracks = @(),
  [string]$SisiLabel = 'Rose'   # SISI pintado de vermelho/rosa; TETE fica na cor padrao
)
$ErrorActionPreference = 'Stop'
$x = New-Object System.Xml.XmlDocument
$x.PreserveWhitespace = $false
$x.Load($In)
$seq = $x.xmeml.sequence
$seq.name = 'TIME LINE'
$sc = $seq.SelectSingleNode('media/video/format/samplecharacteristics')
$sc.width = '1920'; $sc.height = '1080'

function New-Param($doc, $id, $name, $val) {
  $p = $doc.CreateElement('parameter')
  $p.InnerXml = "<parameterid>$id</parameterid><name>$name</name><valuemin>0</valuemin><valuemax>1000</valuemax><value>$val</value>"
  return $p
}
function Add-Layout($doc, $clip, $scale, $h, $v, $l, $r, $t, $b) {
  $f1 = $doc.CreateElement('filter')
  $f1.InnerXml = "<effect><name>Basic Motion</name><effectid>basic</effectid><effectcategory>motion</effectcategory><effecttype>motion</effecttype><mediatype>video</mediatype><parameter><parameterid>scale</parameterid><name>Scale</name><valuemin>0</valuemin><valuemax>1000</valuemax><value>$scale</value></parameter><parameter><parameterid>rotation</parameterid><name>Rotation</name><valuemin>-8640</valuemin><valuemax>8640</valuemax><value>0</value></parameter><parameter><parameterid>center</parameterid><name>Center</name><value><horiz>$h</horiz><vert>$v</vert></value></parameter><parameter><parameterid>centerOffset</parameterid><name>Anchor Point</name><value><horiz>0</horiz><vert>0</vert></value></parameter></effect>"
  $f2 = $doc.CreateElement('filter')
  $f2.InnerXml = "<effect><name>Crop</name><effectid>crop</effectid><effectcategory>motion</effectcategory><effecttype>motion</effecttype><mediatype>video</mediatype><parameter><parameterid>left</parameterid><name>left</name><valuemin>0</valuemin><valuemax>100</valuemax><value>$l</value></parameter><parameter><parameterid>right</parameterid><name>right</name><valuemin>0</valuemin><valuemax>100</valuemax><value>$r</value></parameter><parameter><parameterid>top</parameterid><name>top</name><valuemin>0</valuemin><valuemax>100</valuemax><value>$t</value></parameter><parameter><parameterid>bottom</parameterid><name>bottom</name><valuemin>0</valuemin><valuemax>100</valuemax><value>$b</value></parameter></effect>"
  $firstLink = $clip.SelectSingleNode('link')
  if ($firstLink) { [void]$clip.InsertBefore($f1, $firstLink); [void]$clip.InsertBefore($f2, $firstLink) }
  else { [void]$clip.AppendChild($f1); [void]$clip.AppendChild($f2) }
}

# --- Limpeza de audio: remove faixas vazias e renumera os links ---
if ($DropAudioTracks.Count -gt 0) {
  $audio = $seq.SelectSingleNode('media/audio')
  $aTracks = @($audio.SelectNodes('track'))
  $map = @{}; $newIdx = 0
  for ($i = 1; $i -le $aTracks.Count; $i++) {
    if ($DropAudioTracks -contains $i) { [void]$audio.RemoveChild($aTracks[$i-1]) } else { $newIdx++; $map[$i] = $newIdx }
  }
  foreach ($lk in @($seq.SelectNodes('.//clipitem/link'))) {
    if ($lk.mediatype -eq 'audio') {
      $old = [int]$lk.trackindex
      if ($map.ContainsKey($old)) { $lk.trackindex = [string]$map[$old] } else { [void]$lk.ParentNode.RemoveChild($lk) }
    }
  }
}

# --- Cores: SISI em vermelho (video e audio) ---
foreach ($c in @($seq.SelectNodes('.//clipitem'))) {
  if ($c.name -like 'gameplay_SISI*') {
    $lab = $c.SelectSingleNode('labels')
    if (-not $lab) { $lab = $x.CreateElement('labels'); [void]$c.AppendChild($lab) }
    $l2 = $lab.SelectSingleNode('label2')
    if (-not $l2) { $l2 = $x.CreateElement('label2'); [void]$lab.AppendChild($l2) }
    $l2.InnerText = $SisiLabel
  }
}

$video = $seq.SelectSingleNode('media/video')
$tracks = @($video.SelectNodes('track'))
$teteTrack = $tracks[0]; $sisiTrack = $tracks[1]

# Webcam copies (no links, new ids)
$teteCam = $teteTrack.CloneNode($true)
$sisiCam = $sisiTrack.CloneNode($true)
foreach ($tr in @($teteCam, $sisiCam)) {
  foreach ($c in @($tr.SelectNodes('clipitem'))) {
    $c.SetAttribute('id', $c.GetAttribute('id') + ' CAM')
    foreach ($l in @($c.SelectNodes('link'))) { [void]$c.RemoveChild($l) }
    # file element: keep reference only (id) to avoid duplicate full definitions
    $file = $c.SelectSingleNode('file')
    if ($file -and $file.HasChildNodes) { $fid = $file.GetAttribute('id'); $file.RemoveAll(); $file.SetAttribute('id', $fid) }
  }
}
[void]$video.AppendChild($teteCam)
[void]$video.AppendChild($sisiCam)

# Layout values (Premiere position -> center fraction of 1920x1080)
foreach ($c in @($teteTrack.SelectNodes('clipitem'))) { Add-Layout $x $c 100 0.5 0 0 0 0 0 }                  # TETE gameplay: Scale 100, Position (1920,540)
foreach ($c in @($sisiTrack.SelectNodes('clipitem'))) { Add-Layout $x $c 75 0 -0.5 0 0 0 0 }                 # SISI gameplay: Scale 75, Position (960,0)
foreach ($c in @($teteCam.SelectNodes('clipitem')))   { Add-Layout $x $c 37 0.183229 -0.321296 50 0 0 0 }     # TETE cam: equivale a nest webcam_tete 37% em (1667,193)
foreach ($c in @($sisiCam.SelectNodes('clipitem')))   { Add-Layout $x $c 27.75 -0.368229 -0.136296 0 0 0 50 } # SISI cam: equivale a nest 37% em (253,193)

$x.Save($Out)
"ok: tracks=" + $video.SelectNodes('track').Count


