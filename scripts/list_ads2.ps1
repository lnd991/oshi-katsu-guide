$out = @()
Get-ChildItem _posts\*.md | ForEach-Object {
    $c = Get-Content $_.FullName -Raw
    $cat = ''
    if ($c -match 'category:\s*(\w+)') { $cat = $matches[1] }
    $type = 'none'
    if ($c -match 'hb\.afl\.rakuten') { $type = 'rakuten' }
    elseif ($c -match 'store\.shopping\.yahoo') { $type = 'yahoo' }
    elseif ($c -match 'px\.a8\.net') { $type = 'a8' }
    $out += ($_.BaseName + '|' + $cat + '|' + $type)
}
$out | Out-File -Encoding utf8 scripts\ads2_list.txt
$r = ($out | Where-Object { $_ -match '\|rakuten$' }).Count
$y = ($out | Where-Object { $_ -match '\|yahoo$' }).Count
$a = ($out | Where-Object { $_ -match '\|a8$' }).Count
Write-Output ("rakuten=$r yahoo=$y a8=$a total=" + $out.Count)
