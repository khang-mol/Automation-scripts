Attribute VB_Name = "NewMacros"
Sub ResizeImageTo70Percent()
'
' ResizeImageTo80Percent Macro
'
'
With Selection
    .InlineShapes.Item(1).ScaleWidth = 70
    .Range.ParagraphFormat.Alignment = wdAlignParagraphCenter
End With

End Sub

Sub UnicodeList()
'
' UnicodeList Macro
'
'
MsgBox "00D7: ;x; (multiplication sign)" & vbCrLf _
            & "2011: '-' (non-breaking hyphen) or Cmd + Shift + '-'" & vbCrLf _
            & "202F: ' ' (small space)" & vbNewLine _
            & "2060: '' (Zero width no-break space)" & vbCrLf _
            & "2191: '^|' (up arrow)" & vbCrLf _
            & "2212: '-' (Minus)"

End Sub
