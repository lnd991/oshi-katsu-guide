Get-ChildItem _posts\*.md | ForEach-Object {
    $c = Get-Content $_.FullName -Raw
    $cat = ''
    $link = '(none)'
    $adv = '(none)'
    $cta = ''
    if ($c -match 'category:\s*(\w+)') { $cat = $matches[1] }
    if ($c -match 'affiliate_link:\s*"([^"]+)"') { $link = $matches[1] }
    if ($c -match 'affiliate_advertiser:\s*"([^"]+)"') { $adv = $matches[1] }
    if ($c -match 'affiliate_cta:\s*"([^"]+)"') { $cta = $matches[1] }
    if ($link -ne '(none)') {
        Write-Output ($_.BaseName + ' | ' + $cat + ' | ' + $adv + ' | ' + $link + ' | cta:' + $cta)
    }
}
