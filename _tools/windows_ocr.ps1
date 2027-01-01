# Windows標準OCR（日本語）ヘルパー
# 使い方: 画像パスのリストを標準入力で渡す（1行1パス）
# 出力: [{"path": "...", "text": "..."}, ...] を1行JSONで標準出力
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$ErrorActionPreference = 'Stop'

Add-Type -AssemblyName System.Runtime.WindowsRuntime

function Await-WinRT($op, $resultType) {
    $method = [System.WindowsRuntimeSystemExtensions].GetMethods() |
        Where-Object { $_.Name -eq 'AsTask' -and $_.IsGenericMethod -and $_.GetGenericArguments().Count -eq 1 -and $_.GetParameters().Count -eq 1 } |
        Select-Object -First 1
    $task = $method.MakeGenericMethod($resultType).Invoke($null, @($op))
    $task.GetAwaiter().GetResult()
}

$ocrType     = [Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime]
$langType    = [Windows.Globalization.Language, Windows.Foundation, ContentType = WindowsRuntime]
$fileType    = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$streamType  = [Windows.Storage.Streams.IRandomAccessStream, Windows.Storage.Streams, ContentType = WindowsRuntime]
$decoderType = [Windows.Graphics.Imaging.BitmapDecoder, Windows.Graphics.Imaging, ContentType = WindowsRuntime]
$bitmapType  = [Windows.Graphics.Imaging.SoftwareBitmap, Windows.Graphics.Imaging, ContentType = WindowsRuntime]
$resultType  = [Windows.Media.Ocr.OcrResult, Windows.Foundation, ContentType = WindowsRuntime]
$accessMode  = [Windows.Storage.FileAccessMode, Windows.Storage, ContentType = WindowsRuntime]

$lang = [Activator]::CreateInstance($langType, 'ja')
$engine = $ocrType::TryCreateFromLanguage($lang)
if (-not $engine) { throw 'OCR engine (ja) unavailable' }

$raw = [Console]::In.ReadToEnd()
$paths = $raw -split "`r?`n" | Where-Object { $_.Trim() }

$out = @()
foreach ($path in $paths) {
    $file = Await-WinRT ($fileType::GetFileFromPathAsync($path)) $fileType
    $stream = Await-WinRT ($file.OpenAsync($accessMode::Read)) $streamType
    $decoder = Await-WinRT ($decoderType::CreateAsync($stream)) $decoderType
    $bitmap = Await-WinRT ($decoder.GetSoftwareBitmapAsync()) $bitmapType
    $result = Await-WinRT ($engine.RecognizeAsync($bitmap)) $resultType
    $out += @{ path = $path; text = $result.Text }
    $stream.Dispose()
}

ConvertTo-Json -InputObject @($out) -Compress
