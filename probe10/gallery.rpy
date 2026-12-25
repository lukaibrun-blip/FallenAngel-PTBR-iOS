init python:

    def MaxScale(img, minwidth=config.screen_width, minheight=config.screen_height):
        currwidth, currheight = renpy.image_size(img)
        xscale = float(minwidth) / currwidth
        yscale = float(minheight) / currheight
        
        if xscale > yscale:
            maxscale = xscale
        else:
            maxscale = yscale
        
        return im.FactorScale(img, maxscale, maxscale)
    def MinScale(img, maxwidth=config.screen_width, maxheight=config.screen_height):
        currwidth, currheight = renpy.image_size(img)
        xscale = float(maxwidth) / currwidth
        yscale = float(maxheight) / currheight
        
        if xscale < yscale:
            minscale = xscale
        else:
            minscale = yscale
        
        return im.FactorScale(img, minscale, minscale)

    maxnumx = 2
    maxnumy = 3
    maxthumbx = config.screen_width / (maxnumx + 1)
    maxthumby = config.screen_height / (maxnumy + 1)
    maxperpage = maxnumx * maxnumy
    gallery_page = 0
    closeup_page = 0

    class GalleryItem:
        def __init__(self, name, images, thumb, locked="lockedthumb"):
            self.name = name
            self.images = images
            self.thumb = thumb
            self.locked = locked
            self.refresh_lock()
        def num_images(self):
            return len(self.images)
        
        def refresh_lock(self):
            self.num_unlocked = 0
            lockme = False
            for img in self.images:
                if not renpy.seen_image(img):
                    lockme = True
                else:
                    self.num_unlocked += 1
            self.is_locked = lockme

    gallery_items = []
    gallery_items.append(GalleryItem("Sunday Sweet", ["s_cg4"], "thumbs_cg4"))
    gallery_items.append(GalleryItem("Mistletoe", ["s_cg5"], "thumbs_cg5"))
    gallery_items.append(GalleryItem("Crescendo", ["s_cg6"], "thumbs_cg6"))
    gallery_items.append(GalleryItem("Memories", ["s_cg7"], "thumbs_cg7"))

    gallery_items.append(GalleryItem("Fireworks", ["y_cg4"], "thumby_cg4"))
    gallery_items.append(GalleryItem("Intensity", ["y_cgh_1"], "thumby_cgh_1"))
    gallery_items.append(GalleryItem("Passion", ["y_cg5"], "thumby_cgh_2"))

    gallery_items.append(GalleryItem("Hello", ["n_cg4"], "thumbn_cg4"))
    gallery_items.append(GalleryItem("It's Over", ["n_cg7"], "thumbn_cg5"))
    gallery_items.append(GalleryItem("Ashes", ["n_cg8"], "thumbn_cg6"))










init -501 screen gallery:
    tag menu
    add "menu_bg"

    $ start = gallery_page * maxperpage
    $ end = min(start + maxperpage - 1, len(gallery_items) - 1)

    use game_menu(_("Gallery")):
        style_prefix "gallery"
        vbox:
            xoffset 10
            yoffset -45






            grid maxnumx maxnumy:
                xfill True
                yfill True

                for i in range(start, end + 1):
                    $ gallery_items[i].refresh_lock()
                    if gallery_items[i].is_locked:
                        add gallery_items[i].locked:
                            xalign 0.5
                            yalign 0.5
                    else:
                        imagebutton idle gallery_items[i].thumb:
                            action Show("gallery_closeup", dissolve, gallery_items[i].images)
                            xalign 0.5
                            yalign 0.5

                for i in range(end + 1, start + maxperpage):
                    null

            if gallery_page > 0:
                textbutton "Previous":
                    action SetVariable("gallery_page", gallery_page - 1)
                    xalign 0.85
                    yalign 0.98
            if (gallery_page + 1) * maxperpage < len(gallery_items):
                textbutton "Next":
                    action SetVariable("gallery_page", gallery_page + 1)
                    xalign 0.95
                    yalign 0.98






init -501 screen gallery_closeup(images):

    add images[closeup_page] at truecenter

    if closeup_page > 0:
        textbutton "Previous":
            action SetVariable("closeup_page", closeup_page - 1)
            xalign 0.85
            yalign 0.98
    if closeup_page < len(images) - 1:
        textbutton "Next":
            action SetVariable("closeup_page", closeup_page + 1)
            xalign 0.95
            yalign 0.98

    textbutton "Return":
        action [SetVariable("closeup_page", 0), Hide("gallery_closeup", dissolve)]
        xalign 0.5
        yalign 0.98



style gallery_vbox is vbox

style gallery_button_text is gui_button_text

style gallery_button_text:
    size 30
    properties gui.button_properties("extras_button")
    font "gui/font/RifficFree-Bold.ttf"
    color "#fff"
    outlines [(4, "#3ab7ff", 0, 0), (2, "#3ab7ff", 2, 2)]
    hover_outlines [(4, "#a6e0fe", 0, 0), (2, "#a6e0fe", 2, 2)]
    insensitive_outlines [(4, "#ccf4fe", 0, 0), (2, "#ccf4fe", 2, 2)]
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
