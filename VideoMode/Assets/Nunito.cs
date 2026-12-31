using Dolphin.Graphics;

// Reuse the embedded artwork in both retained mesh and immediate text paths.
internal static class Nunito
{
    internal static Font Load()
    {
        var glyphs=new FontGlyph[96];
        for(int i=0;i<glyphs.Length;i++)
            glyphs[i]=new FontGlyph(new RectF(i%16*32,i/16*40,32,40),IplFontData.Widths[i]);
        var atlas=Texture2D.FromPngAlpha(IplFontData.Png,true);
        try{return Font.FromAtlas(new[]{atlas},glyphs,40,40);}
        catch{atlas.Dispose();throw;}
    }

    // Retained HUD meshes share the same source rectangles and advances as DrawText.
    // These meshes use a centered 640x480 camera with Y increasing upwards.
    internal static float WriteGlyph(Font font,char c,VertexPositionColorTexture[] vertices,int at,
                                     float x,float y,float scale,Color32 color)
    {
        var glyph=font.GetGlyph(c);
        var source=glyph.Source;
        float u=source.X/font.Texture.Width,v=source.Y/font.Texture.Height;
        float u1=u+source.Width/font.Texture.Width,v1=v+source.Height/font.Texture.Height;
        float right=x+source.Width*scale,bottom=y+source.Height*scale;
        vertices[at]=Vertex(x,y,u,v,color);
        vertices[at+1]=Vertex(right,y,u1,v,color);
        vertices[at+2]=Vertex(right,bottom,u1,v1,color);
        vertices[at+3]=Vertex(x,bottom,u,v1,color);
        return glyph.Advance*scale;
    }

    private static VertexPositionColorTexture Vertex(float x,float y,float u,float v,Color32 color)
        =>new VertexPositionColorTexture(new Vector3(x-320,240-y,0),color,new Vector2(u,v));

    internal static void Release(Font font)
    {
        var atlas=font.Texture;
        font.Dispose();
        atlas.Dispose();
    }
}
