# PowerShell script to convert SWE COVER.docx to PDF using Word automation

$ErrorActionPreference = "Stop"

try {
    Write-Host "Starting conversion of SWE COVER.docx to PDF..." -ForegroundColor Cyan
    
    # Create Word application object
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    
    # File paths
    $docxPath = "m:\Program all\QuizCraft SDP\REPORT\SWE COVER.docx"
    $pdfPath = "m:\Program all\QuizCraft SDP\REPORT\SWE_COVER.pdf"
    
    # Check if DOCX exists
    if (-not (Test-Path $docxPath)) {
        throw "DOCX file not found: $docxPath"
    }
    
    Write-Host "Opening DOCX file..." -ForegroundColor Yellow
    $doc = $word.Documents.Open($docxPath)
    
    # Delete existing PDF if present
    if (Test-Path $pdfPath) {
        Write-Host "Removing existing PDF..." -ForegroundColor Yellow
        Remove-Item $pdfPath -Force
    }
    
    Write-Host "Converting to PDF..." -ForegroundColor Yellow
    # SaveAs with format 17 = PDF
    $doc.SaveAs([ref]$pdfPath, [ref]17)
    
    # Close document and quit Word
    $doc.Close()
    $word.Quit()
    
    # Release COM objects
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($doc) | Out-Null
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
    [System.GC]::Collect()
    [System.GC]::WaitForPendingFinalizers()
    
    Write-Host "`n✅ SUCCESS! Converted to: $pdfPath" -ForegroundColor Green
    Write-Host "`nNext step: Run 'pdflatex QuizCraft_SDP_Complete_Report.tex'" -ForegroundColor Cyan
    
} catch {
    Write-Host "`n❌ ERROR: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "`nPlease convert manually using Word:" -ForegroundColor Yellow
    Write-Host "1. Open 'SWE COVER.docx' in Microsoft Word" -ForegroundColor Yellow
    Write-Host "2. File → Save As → PDF" -ForegroundColor Yellow
    Write-Host "3. Name it 'SWE_COVER.pdf' in the same folder" -ForegroundColor Yellow
    exit 1
}
