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
