' VBScript per convertire DOC in DOCX usando Microsoft Word
' Uso: cscript convert_doc_to_docx.vbs input.doc output.docx

Option Explicit

Dim objWord, objDoc
Dim strInputFile, strOutputFile
Dim wdFormatDocumentDefault

' Costante per il formato DOCX
wdFormatDocumentDefault = 16

' Verifica argomenti
If WScript.Arguments.Count < 2 Then
    WScript.Echo "Uso: cscript convert_doc_to_docx.vbs input.doc output.docx"
    WScript.Quit 1
End If

strInputFile = WScript.Arguments(0)
strOutputFile = WScript.Arguments(1)

' Verifica esistenza file input
Dim objFSO
Set objFSO = CreateObject("Scripting.FileSystemObject")
If Not objFSO.FileExists(strInputFile) Then
    WScript.Echo "Errore: File non trovato - " & strInputFile
    WScript.Quit 1
End If

' Ottieni path assoluti
strInputFile = objFSO.GetAbsolutePathName(strInputFile)
strOutputFile = objFSO.GetAbsolutePathName(strOutputFile)

On Error Resume Next

' Crea istanza Word
Set objWord = CreateObject("Word.Application")
If Err.Number <> 0 Then
    WScript.Echo "Errore: Impossibile avviare Microsoft Word"
    WScript.Quit 1
End If

' Disabilita finestre e alert
objWord.Visible = False
objWord.DisplayAlerts = 0 ' wdAlertsNone

' Apri documento
Set objDoc = objWord.Documents.Open(strInputFile)
If Err.Number <> 0 Then
    WScript.Echo "Errore: Impossibile aprire " & strInputFile
    objWord.Quit
    WScript.Quit 1
End If

' Salva come DOCX
objDoc.SaveAs2 strOutputFile, wdFormatDocumentDefault
If Err.Number <> 0 Then
    WScript.Echo "Errore: Impossibile salvare " & strOutputFile
    objDoc.Close False
    objWord.Quit
    WScript.Quit 1
End If

' Chiudi documento
objDoc.Close False

' Chiudi Word
objWord.Quit

' Cleanup
Set objDoc = Nothing
Set objWord = Nothing
Set objFSO = Nothing

WScript.Quit 0
